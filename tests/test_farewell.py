import unittest

from greeting import farewell


class TestFarewell(unittest.TestCase):
    def test_named_farewell(self):
        self.assertEqual(farewell("Alice"), "Goodbye, Alice!")

    def test_surrounding_whitespace(self):
        self.assertEqual(farewell("  Ada Lovelace  "), "Goodbye, Ada Lovelace!")

    def test_blank_name_defaults_to_world(self):
        for name in ("", "   ", "\t\n"):
            with self.subTest(name=name):
                self.assertEqual(farewell(name), "Goodbye, world!")
