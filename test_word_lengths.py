import unittest

from word_lengths import word_lengths


class TestWordLengths(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(word_lengths(""), [])

    def test_whitespace_only(self):
        self.assertEqual(word_lengths("  \t\n  "), [])

    def test_unicode_whitespace(self):
        self.assertEqual(word_lengths("one\u2003two\u00a0four"), [3, 3, 4])

    def test_multiple_words_in_order(self):
        self.assertEqual(word_lengths("a hello to cat"), [1, 5, 2, 3])

    def test_punctuation(self):
        self.assertEqual(word_lengths("Hello, world! ..."), [6, 6, 3])


if __name__ == "__main__":
    unittest.main()
