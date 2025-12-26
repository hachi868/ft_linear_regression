import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import estimate_price

class TestEstimatePrice(unittest.TestCase):
    def test_normal_case(self):
        result = estimate_price(50000, 8481.17, -0.0213)
        expected = 8481.17 + (-0.0213 * 50000)
        self.assertAlmostEqual(result, expected, places=2)

    def test_zero_mileage(self):
        result = estimate_price(0, 8481.17, -0.0213)
        self.assertEqual(result, 8481.17)

    def test_negative_mileage_raises_error(self):
        with self.assertRaises(ValueError):
            estimate_price(-100, 8481, -0.02)

    def test_none_raises_error(self):
        with self.assertRaises(TypeError):
            estimate_price(None, 8481, -0.02)

    def test_string_raises_error(self):
        with self.assertRaises(TypeError):
            estimate_price("abc", 8481, -0.02)

    def test_nan_raises_error(self):
        with self.assertRaises(ValueError):
            estimate_price(float('nan'), 8481, -0.02)

    def test_inf_raises_error(self):
        with self.assertRaises(ValueError):
            estimate_price(float('inf'), 8481, -0.02)

    def test_negative_result(self):
        # High mileage results in negative price
        result = estimate_price(500000, 8481.17, -0.0213)
        expected = 8481.17 + (-0.0213 * 500000)
        # Verify that negative values are returned as-is (needed for train.py)
        self.assertLess(result, 0)
        self.assertAlmostEqual(result, expected, places=2)

if __name__ == '__main__':
    unittest.main()
