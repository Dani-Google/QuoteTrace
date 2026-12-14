"""Check direct quotes in RAG outputs against the passages they cite."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata


def normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def contains(passage, quote):
    # Don't accept "5 days" inside "15 days", or "paid" inside "unpaid".
    left = r"(?<!\w)" if re.match(r"\w", quote[0]) else ""
    right = r"(?!\w)" if re.match(r"\w", quote[-1]) else ""
    return bool(re.search(left + re.escape(quote) + right, normalize(passage)))


def check(record):
    if not isinstance(record, dict):
        raise ValueError("expected an object")
    passages = record.get("sources")
    if not isinstance(passages, dict) or not all(
        key.strip() and isinstance(value, str) for key, value in passages.items()
    ):
        raise ValueError("sources must map source IDs to text")
    for key in ("quote", "cite"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"expected nonempty {key}")
    quote = normalize(record["quote"])
    cited = record["cite"]
    matches = [key for key, text in passages.items() if contains(text, quote)]
    if cited not in passages:
        status = "unknown_source"
    elif cited in matches:
        status = "matched"
    elif matches:
        status = "wrong_source"
    else:
        status = "missing"
    return {"status": status, "matches": matches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 JSON Lines file or - for stdin")
    args = parser.parse_args()
    code = 0
    count = 0
    try:
        stream = sys.stdin if args.input == "-" else Path(args.input).open(encoding="utf-8")
        with stream:
            for line, raw in enumerate(stream, 1):
                if not raw.strip():
                    continue
                count += 1
                try:
                    result = check(json.loads(raw))
                except ValueError as error:
                    print(f"line {line}: {error}", file=sys.stderr)
                    code = 2
                    continue
                print(json.dumps({"line": line, **result}, ensure_ascii=False))
                if result["status"] != "matched":
                    code = max(code, 1)
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 2
    if not count:
        print("expected at least one record", file=sys.stderr)
        return 2
    return code


if __name__ == "__main__":
    sys.exit(main())
