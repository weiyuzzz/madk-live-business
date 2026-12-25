import unittest

from first_word import first_word


class FirstWordTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(first_word(""), "")

    def test_whitespace_only(self):
        self.assertEqual(first_word(" \t\n "), "")

    def test_unicode_spaces(self):
        self.assertEqual(first_word("\u2003hello\u00a0world"), "hello")

    def test_multiple_words(self):
        self.assertEqual(first_word("  one two three"), "one")

    def test_preserves_punctuation(self):
        self.assertEqual(first_word("What's-up?! next"), "What's-up?!")
