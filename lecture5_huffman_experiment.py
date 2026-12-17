"""المحاضرة 5 (Greedy): ضغط البيانات بـ Huffman Coding."""
import heapq
import random
import time
from itertools import count
import csv
from pathlib import Path

HERE = Path(__file__).parent


def huffman_codes(freq):
    """ترجع قاموس {رمز: كود}. بندمج أقل اتنين تكرارًا كل مرة."""
    order = count()  # لكسر التساوي داخل الـ heap
    heap = [(f, next(order), symbol) for symbol, f in freq.items()]
    heapq.heapify(heap)
    if not heap:
        return {}
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, next(order), (left, right)))

    codes = {}
    stack = [(heap[0][2], "")]
    while stack:
        node, code = stack.pop()
        if isinstance(node, tuple):
            stack.append((node[0], code + "0"))
            stack.append((node[1], code + "1"))
        else:
            codes[node] = code or "0"
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, codes):
    reverse = {code: symbol for symbol, code in codes.items()}
    result, current = [], ""
    for bit in bits:
        current += bit
        if current in reverse:
            result.append(reverse[current])
            current = ""
    return "".join(result)


def save_csv(header, rows):
    with open(HERE / "lecture5_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def save_plot(xs, series, xlabel, ylabel, title, log=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.figure(figsize=(8, 5))
    for label, ys in series.items():
        plt.plot(xs, ys, "o-", label=label)
    if log:
        plt.xscale("log")
        plt.yscale("log")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(HERE / "lecture5_running_time_analysis.png", dpi=120)
    plt.close()


def main():
    # مثال المحاضرة
    freq = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
    codes = huffman_codes(freq)
    total = sum(freq[s] * len(codes[s]) for s in freq)
    print("Codes:", codes)
    print(f"Huffman: {total} bits, fixed 3-bit: {sum(freq.values()) * 3} bits")

    random.seed(5)
    rows = []
    for n in (1_000, 5_000, 10_000, 50_000, 100_000):
        text = "".join(random.choices("LBSQX", weights=list(freq.values()), k=n))
        start = time.perf_counter()
        counts = {s: text.count(s) for s in set(text)}
        c = huffman_codes(counts)
        bits = encode(text, c)
        ms = (time.perf_counter() - start) * 1000
        assert decode(bits, c) == text
        rows.append([n, n * 3, len(bits), round(ms, 3)])
        print(rows[-1])
    save_csv(["n", "fixed_bits", "huffman_bits", "encode_ms"], rows)
    save_plot([r[0] for r in rows], {"Huffman encode": [r[3] for r in rows]},
              "text length n", "time (ms)", "Huffman Coding")


if __name__ == "__main__":
    main()
