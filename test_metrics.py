import unittest
from src.metrics import evaluate

class TestMetrics(unittest.TestCase):
    def test_perfect(self):
        result = evaluate([1, 2], [1, 2])
        self.assertEqual(result['rmse'], 0)
        self.assertEqual(result['r2'], 1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate([0], [1])
    def test_bias(self):
        self.assertAlmostEqual(evaluate([10], [11])['mape_percent'], 10)
