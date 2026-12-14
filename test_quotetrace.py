import json
import unittest
from pathlib import Path

from quotetrace import check, unique_object


class TestQuotes(unittest.TestCase):
    def test_examples(self):
        files = sorted(Path(__file__).with_name("cases").glob("*.jsonl"))
        self.assertTrue(files)
        for path in files:
            lines = path.read_text(encoding="utf-8").splitlines()
            self.assertTrue(lines, f"{path.name} needs at least one example")
            for number, line in enumerate(lines, 1):
                with self.subTest(file=path.name, line=number):
                    record = json.loads(line, object_pairs_hook=unique_object)
                    self.assertIsInstance(record, dict, "Use one JSON object per line")
                    self.assertIn("expected", record, 'Add an "expected" status')
                    self.assertEqual(check(record)["status"], record["expected"])

    def test_other_passages(self):
        result = check(
            {
                "quote": "abc",
                "cite": "a",
                "sources": {"a": "xyz", "b": "abc", "c": "abc"},
            }
        )
        self.assertEqual(result, {"status": "wrong_source", "matches": ["b", "c"]})

    def test_empty_quote(self):
        with self.assertRaises(ValueError):
            check({"quote": " ", "cite": "a", "sources": {"a": "xyz"}})

    def test_duplicate_source_id(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            json.loads(
                '{"sources":{"x":"first","x":"second"}}',
                object_pairs_hook=unique_object,
            )

    def test_invalid_source_id(self):
        with self.assertRaises(ValueError):
            check({"quote": "text", "cite": "x", "sources": {1: "text"}})

    def test_literal_regex_characters(self):
        self.assertEqual(
            check({"quote": "C++", "cite": "a", "sources": {"a": "Written in C++."}}),
            {"status": "matched", "matches": ["a"]},
        )
        self.assertEqual(
            check({"quote": "a.b", "cite": "a", "sources": {"a": "See a.b."}}),
            {"status": "matched", "matches": ["a"]},
        )
        self.assertEqual(
            check({"quote": "a.b", "cite": "a", "sources": {"a": "See axb."}}),
            {"status": "missing", "matches": []},
        )
