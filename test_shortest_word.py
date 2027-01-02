import unittest

from shortest_word import shortest_word


class TestShortestWord(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(shortest_word(""), "")

    def test_whitespace_only(self):
        self.assertEqual(shortest_word(" \t\n  "), "")

    def test_unicode_whitespace(self):
        self.assertEqual(shortest_word("hello\u2003é\u00a0world"), "é")

    def test_tie_selects_first(self):
        self.assertEqual(shortest_word("longer cat dog"), "cat")

    def test_preserves_case_and_punctuation(self):
        self.assertEqual(shortest_word("hello Hi! world"), "Hi!")


if __name__ == "__main__":
    unittest.main()
