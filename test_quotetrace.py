import json
from pathlib import Path
import unittest

from quotetrace import check


class TestQuotes(unittest.TestCase):
    def test_examples(self):
        files = sorted(Path(__file__).with_name("cases").glob("*.jsonl"))
        self.assertTrue(files)
        for path in files:
            lines = path.read_text(encoding="utf-8").splitlines()
            self.assertTrue(lines)
            for number, line in enumerate(lines, 1):
                with self.subTest(file=path.name, line=number):
                    record = json.loads(line)
                    self.assertEqual(check(record)["status"], record["expected"])

    def test_other_passages(self):
        result = check(dict(quote="abc", cite="a", sources={"a":"xyz", "b":"abc", "c":"abc"}))
        self.assertEqual(result, {"status":"wrong_source", "matches":["b", "c"]})

    def test_empty_quote(self):
        with self.assertRaises(ValueError):
            check(dict(quote=" ", cite="a", sources={"a":"xyz"}))
