# Pick a contribution

Comment on the issue before starting. Use invented data. Each task is independent.

## Beginner · PDF whitespace
Add cases/pdf.jsonl with a line break inside a quote in a passage. Expect matched for folded whitespace and missing for a changed word.

## Beginner · Duplicate evidence
Add a test in test_quotetrace.py citing the second of two matching passages. Assert matched and both IDs in order.

## Beginner · Urdu punctuation
Add cases/urdu.jsonl with an Urdu phrase followed by a full stop and a near miss with a changed word. Expect matched and missing respectively.

## Beginner · Case sensitivity
Document a pair of examples in README.md showing why US and us differ. Include matching JSONL cases.

## Beginner · Copied spreadsheet text
Add a fixture with nonbreaking spaces and tabs. Verify whitespace folding and a near miss with a different number.

## Beginner · Unknown citation with evidence
Test that an absent ID still returns the IDs of matching sources in test_quotetrace.py.

## Beginner · Literal regex characters
Add tests for C++ and a.b. Verify that a.b cannot match axb.

## Beginner · Document exit codes in CI
Add a minimal GitHub Actions usage example in README.md. Include one passing synthetic file and explain how to retain a failed report.

## CLI · Mixed valid and invalid rows
Use subprocess to test malformed JSON followed by a valid line. Verify exit 2, stderr line 1 and stdout line 2.

## CLI · Summary mode
Add an opt-in --summary flag printing counts per status to stderr. Preserve stdout and exit codes. Test all four statuses.

## CLI · Duplicate source keys
Detect duplicate keys in JSON input and report the line number. Test repeated source IDs and valid separate records.

## Browser · Add a third source
Allow adding and deleting extra sources. Keep the citation selector and downloaded JSONL in sync and test removal of the selected source.

## Browser · Highlight matching words
Show the matched excerpt in context using safe text nodes. Verify whitespace folding and literal HTML in the input.

## Matching · Decimal fragments
Prevent a quote of 5 days matching 1.5 days. Preserve ordinary sentence punctuation. Cover the CLI and browser.

## Benchmark · Multilingual fixtures
Add a script reporting accuracy by fixture file for cases/*.jsonl. Show total and failed counts, and test a deliberately wrong expected value.
