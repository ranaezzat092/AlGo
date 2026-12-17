import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lecture5_huffman_experiment import decode, encode, huffman_codes


class TestHuffman(unittest.TestCase):
    def test_lecture_example(self):
        freq = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
        codes = huffman_codes(freq)
        self.assertEqual(sum(freq[s] * len(codes[s]) for s in freq), 215)

    def test_round_trip(self):
        for text in ("", "aaaa", "abracadabra"):
            codes = huffman_codes({c: text.count(c) for c in set(text)})
            self.assertEqual(decode(encode(text, codes), codes), text)


if __name__ == "__main__":
    unittest.main()
