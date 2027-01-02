import unittest

from normalize_label import normalize_label


class TestNormalizeLabel(unittest.TestCase):
    def test_padded_mixed_case(self):
        self.assertEqual(normalize_label("  mAdK  "), "MADK")

    def test_surrounding_whitespace(self):
        self.assertEqual(normalize_label("\tLABEL\n"), "LABEL")

    def test_empty_string(self):
        self.assertEqual(normalize_label(""), "")

    def test_whitespace_only(self):
        self.assertEqual(normalize_label(" \t\n "), "")

    def test_preserves_internal_spaces(self):
        self.assertEqual(normalize_label("Blue  Sky"), "BLUE  SKY")


if __name__ == "__main__":
    unittest.main()
