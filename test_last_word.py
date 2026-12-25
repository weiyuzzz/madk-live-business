import unittest

from last_word import last_word


class LastWordTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(last_word(""), "")

    def test_whitespace_only(self):
        self.assertEqual(last_word(" \t\n"), "")

    def test_unicode_whitespace(self):
        self.assertEqual(last_word("one\u2003two\u00a0"), "two")

    def test_multiple_words_with_trailing_whitespace(self):
        self.assertEqual(last_word("one two three  \t\n"), "three")

    def test_preserves_case_and_punctuation(self):
        self.assertEqual(last_word("Hello WoRld!?"), "WoRld!?")
