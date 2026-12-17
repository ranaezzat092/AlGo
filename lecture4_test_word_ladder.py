import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lecture4_word_ladder_experiment import WORDS, build_graph, shortest_ladder


class TestWordLadder(unittest.TestCase):
    def setUp(self):
        self.graph = build_graph(WORDS)

    def test_hit_to_cog(self):
        ladder = shortest_ladder(self.graph, "hit", "cog")
        self.assertEqual(len(ladder), 5)
        for a, b in zip(ladder, ladder[1:]):
            self.assertEqual(sum(x != y for x, y in zip(a, b)), 1)

    def test_no_path(self):
        self.assertIsNone(shortest_ladder(self.graph, "hit", "cold"))
        self.assertIsNone(shortest_ladder(self.graph, "hit", "zzz"))


if __name__ == "__main__":
    unittest.main()
