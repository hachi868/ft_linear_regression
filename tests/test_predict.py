import unittest
import sys
import os
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from predict import load_model

class TestLoadModel(unittest.TestCase):
    def test_load_nonexistent_model(self):
        theta0, theta1 = load_model('nonexistent_file.json')
        self.assertEqual(theta0, 0.0)
        self.assertEqual(theta1, 0.0)

    def test_load_existing_model(self):
        # Create test model file
        test_model_path = 'test_model_temp.json'
        test_data = {
            'theta0': 8481.17,
            'theta1': -0.0213
        }

        with open(test_model_path, 'w') as f:
            json.dump(test_data, f)

        try:
            theta0, theta1 = load_model(test_model_path)
            self.assertAlmostEqual(theta0, 8481.17, places=2)
            self.assertAlmostEqual(theta1, -0.0213, places=4)
        finally:
            if os.path.exists(test_model_path):
                os.remove(test_model_path)


if __name__ == '__main__':
    unittest.main()
