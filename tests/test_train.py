"""
Tests for train.py (Integration tests)
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import load_data
from train import train_model


class TestTrain(unittest.TestCase):
    """train.py の統合テスト"""

    def test_load_data(self):
        """データ読み込み"""
        mileages, prices = load_data('data/data.csv')
        self.assertEqual(len(mileages), 24)
        self.assertEqual(len(prices), 24)

    def test_theta_values_reasonable(self):
        """theta値が妥当な範囲か"""
        mileages, prices = load_data('data/data.csv')
        theta0, theta1 = train_model(mileages, prices)
        # Base price should be positive
        self.assertGreater(theta0, 0)
        # Price should decrease with mileage
        self.assertLess(theta1, 0)


if __name__ == '__main__':
    unittest.main()