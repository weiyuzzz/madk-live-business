import unittest

from compact_spaces import compact_spaces


class TestCompactSpaces(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(compact_spaces(""), "")

    def test_whitespace_only(self):
        self.assertEqual(compact_spaces(" \t\n  "), "")

    def test_mixed_whitespace(self):
        self.assertEqual(compact_spaces("\tOne  two\r\nthree\n"), "One two three")

    def test_unicode_whitespace(self):
        self.assertEqual(compact_spaces("a\u00a0b\u2003c"), "a b c")

    def test_preserves_case_and_punctuation(self):
        self.assertEqual(compact_spaces("Hi,   O'Neil!  OK?"), "Hi, O'Neil! OK?")
