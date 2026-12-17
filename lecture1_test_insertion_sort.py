import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lecture1_insertion_sort_experiment import insertion_sort, merge_sort


class TestSorting(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(insertion_sort([4, 3, 2, 1])[1:], (6, 6))
        self.assertEqual(insertion_sort([1, 2, 3, 4])[1:], (3, 0))

    def test_sorts(self):
        for n in (0, 1, 2, 50):
            data = [random.randint(0, 20) for _ in range(n)]
            self.assertEqual(insertion_sort(data)[0], sorted(data))
            self.assertEqual(merge_sort(data), sorted(data))


if __name__ == "__main__":
    unittest.main()
