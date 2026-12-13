import unittest

from greeting import greet


class TestGreetingPunctuation(unittest.TestCase):
    def test_trailing_punctuation_is_normalized(self):
        for name in ("Alice!", "Alice!!!", "Alice.", "Alice?!", " Alice 。！？  "):
            with self.subTest(name=name):
                self.assertEqual(greet(name), "Hello, Alice!")

    def test_internal_punctuation_is_preserved(self):
        self.assertEqual(greet("Anne-Marie O'Neil..."), "Hello, Anne-Marie O'Neil!")

    def test_punctuation_only_defaults_to_world(self):
        self.assertEqual(greet("?!"), "Hello, world!")
