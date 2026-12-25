import unittest

from longest_word import longest_word


class TestLongestWord(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(longest_word(""), "")

    def test_whitespace_only(self):
        self.assertEqual(longest_word("  \t\n\r  "), "")

    def test_unicode_whitespace(self):
        self.assertEqual(longest_word("one\u2003longest\u00a0two"), "longest")

    def test_tie_selects_first(self):
        self.assertEqual(longest_word("cat horse zebra"), "horse")

    def test_case_and_punctuation_preserved(self):
        self.assertEqual(longest_word("a HeLLo!!! world"), "HeLLo!!!")


if __name__ == "__main__":
    unittest.main()
