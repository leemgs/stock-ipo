import unittest
from input_parsing import parse_price, parse_percentage


class NumericInputTests(unittest.TestCase):
    def test_valid_legacy_inputs(self):
        for value in (100, 100.0, "100"):
            self.assertEqual(parse_price(value), 100)
        for value in (12.5, "12.5"):
            self.assertEqual(parse_percentage(value), 12.5)

    def test_invalid_price(self):
        for value in (True, False, 100.9, "100.9", float("nan"), float("inf"), None, []):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_price(value)

    def test_invalid_percentage(self):
        for value in (True, False, None, [], "NaN", float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_percentage(value)
