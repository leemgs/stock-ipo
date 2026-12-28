from dataclasses import replace
import unittest
from ipo_analyzer import IPOAnalyzer, create_sample_ipo_data

class InputTests(unittest.TestCase):
    def setUp(self):
        self.sample = create_sample_ipo_data()[0]

    def test_sample_is_still_analyzed(self):
        stocks = create_sample_ipo_data()
        self.assertEqual(len(stocks), 5)
        for stock in stocks:
            self.assertTrue(IPOAnalyzer(stocks).evaluate_suitability(stock).reasons)

    def test_nonfinite_values(self):
        for field in ("mandatory_holding_pct", "available_float_pct", "sector_avg_return_pct", "expected_return_pct"):
            for value in (float("nan"), float("inf"), float("-inf")):
                with self.subTest(field=field, value=value):
                    with self.assertRaises(ValueError):
                        replace(self.sample, **{field: value})

    def test_invalid_percentages_and_prices(self):
        for changes in ({"available_float_pct": 101}, {"mandatory_holding_pct": -1},
                        {"ipo_price": 0}, {"price_band_min": self.sample.price_band_max + 1}):
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    replace(self.sample, **changes)

    def test_invalid_text(self):
        for changes in ({"name": ""}, {"sector": None}, {"strengths": "not a list"},
                        {"weaknesses": [123]}):
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    replace(self.sample, **changes)

if __name__ == "__main__":
    unittest.main()
