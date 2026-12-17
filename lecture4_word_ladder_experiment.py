"""المحاضرة 4: Word Ladder بـ BFS وقياس الوقت مقابل V + E."""
import random
import time
from collections import defaultdict, deque
from itertools import product
import csv
from pathlib import Path

HERE = Path(__file__).parent


WORDS = """
hit hot dot dog lot log cog cat bat bad bed red rod rot
cold cord card ward warm word wore core care
head heal teal tell tall tail
""".split()


def build_graph(words):
    """Wildcard buckets (h*t) بدل ما نقارن كل كلمتين ببعض."""
    buckets = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            buckets[word[:i] + "*" + word[i + 1:]].append(word)
    graph = {word: set() for word in words}
    for group in buckets.values():
        for word in group:
            graph[word].update(w for w in group if w != word)
    return graph


def bfs(graph, start):
    parent = {start: None}
    queue = deque([start])
    while queue:
        word = queue.popleft()
        for neighbor in sorted(graph[word]):
            if neighbor not in parent:
                parent[neighbor] = word
                queue.append(neighbor)
    return parent


def path(parent, end):
    result = []
    while end is not None:
        result.append(end)
        end = parent[end]
    return result[::-1]


def shortest_ladder(graph, start, end):
    """ترجع قائمة الكلمات، أو None لو مفيش طريق."""
    if start not in graph or end not in graph:
        return None
    parent = bfs(graph, start)
    return path(parent, end) if end in parent else None


def save_csv(header, rows):
    with open(HERE / "lecture4_results.csv", "w", newline="", encoding="utf-8") as f:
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
    plt.savefig(HERE / "lecture4_running_time_analysis.png", dpi=120)
    plt.close()


def main():
    graph = build_graph(WORDS)
    for start, end in (("hit", "cog"), ("cold", "warm"), ("head", "tail")):
        ladder = shortest_ladder(graph, start, end)
        print(start, end, ":", " -> ".join(ladder) if ladder else "no ladder")

    # كلمات مولدة (كل التباديل من حروف قليلة) عشان نقيس على أحجام أكبر
    random.seed(3)
    pool = ["".join(p) for p in product("abcdefghij", repeat=4)]
    rows = []
    for n in (500, 1000, 2000, 4000, 8000):
        words = random.sample(pool, n)
        g = build_graph(words)
        edges = sum(len(s) for s in g.values()) // 2
        start_time = time.perf_counter()
        for _ in range(5):
            bfs(g, words[0])
        ms = (time.perf_counter() - start_time) * 1000 / 5
        rows.append([n, edges, n + edges, round(ms, 3)])
        print(rows[-1])
    save_csv(["V", "E", "V_plus_E", "bfs_ms"], rows)
    save_plot([r[2] for r in rows], {"BFS": [r[3] for r in rows]},
              "V + E", "time (ms)", "Word Ladder: BFS running time")


if __name__ == "__main__":
    main()
