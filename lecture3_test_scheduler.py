import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lecture3_task_scheduler_experiment import Task, run_order, sorted_list_order


class TestScheduler(unittest.TestCase):
    def test_example(self):
        tasks = [Task("A", 3, 0), Task("B", 9, 1), Task("C", 5, 2), Task("D", 7, 3)]
        self.assertEqual([t.name for t in run_order(tasks)], ["B", "D", "C", "A"])

    def test_matches_sorted_list(self):
        tasks = [Task(str(i), random.randint(1, 5), i) for i in range(100)]
        self.assertEqual(run_order(tasks), sorted_list_order(tasks))

    def test_aging_keeps_all_tasks(self):
        tasks = [Task(str(i), random.randint(1, 5), i) for i in range(30)]
        self.assertEqual(len({t.name for t in run_order(tasks, aging=True)}), 30)


if __name__ == "__main__":
    unittest.main()
