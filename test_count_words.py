import unittest

from count_words import count_words


class TestCountWords(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_words(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_words("  \t\n "), 0)

    def test_mixed_whitespace(self):
        self.assertEqual(count_words("\tone  two\r\nthree\n"), 3)

    def test_unicode_spaces(self):
        self.assertEqual(count_words("one\u00a0two\u2003three"), 3)

    def test_punctuation_within_words(self):
        self.assertEqual(count_words("don't split-here a.b"), 3)
