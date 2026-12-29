import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from rowcheck import check


class Tests(unittest.TestCase):

    def test_headers_and_width(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('id,ID,\n1,2', encoding="utf8")
            self.assertEqual(len(list(check(path))), 3)

    def test_quoted(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('a,b\n1,"two,three"', encoding="utf8")
            self.assertEqual(len(list(check(path))), 0)

    def test_empty(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('', encoding="utf8")
            self.assertEqual(len(list(check(path))), 1)

    def test_multiline_field(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('name,note\nKai,"first\nsecond"', encoding="utf8")
            findings = list(check(path))
            self.assertEqual(len(findings), 0)
