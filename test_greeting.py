import unittest

from greeting import greet


class TestGreet(unittest.TestCase):
    def test_normal_name(self):
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_name_with_surrounding_whitespace(self):
        self.assertEqual(greet("  Alice  "), "Hello, Alice!")

    def test_empty_name_defaults_to_world(self):
        self.assertEqual(greet(""), "Hello, world!")

    def test_whitespace_only_name_defaults_to_world(self):
        self.assertEqual(greet("   "), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
