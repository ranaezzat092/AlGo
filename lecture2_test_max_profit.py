import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lecture2_max_profit_experiment import best_trade_divide, best_trade_linear


class TestMaxProfit(unittest.TestCase):
    def test_against_brute_force(self):
        for _ in range(500):
            p = [random.randint(1, 50) for _ in range(random.randint(0, 20))]
            expected = max([0] + [p[j] - p[i] for i in range(len(p))
                                  for j in range(i + 1, len(p))])
            for func in (best_trade_divide, best_trade_linear):
                buy, sell, profit = func(p)
                self.assertEqual(profit, expected)
                if buy is not None:
                    self.assertLess(buy, sell)
                    self.assertEqual(p[sell] - p[buy], profit)


if __name__ == "__main__":
    unittest.main()
