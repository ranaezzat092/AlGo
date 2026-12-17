"""المحاضرة 1: تحليل عملي لـ Insertion Sort ومقارنته بـ Merge Sort."""
import random
import time
import csv
from pathlib import Path

HERE = Path(__file__).parent


def insertion_sort(data):
    """ترجع (نسخة مرتبة، عدد المقارنات، عدد الإزاحات)."""
    a = list(data)
    comparisons = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] <= key:
                break
            a[j + 1] = a[j]
            shifts += 1
            j -= 1
        a[j + 1] = key
    return a, comparisons, shifts


def merge_sort(data):
    if len(data) <= 1:
        return list(data)
    mid = len(data) // 2
    left, right = merge_sort(data[:mid]), merge_sort(data[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def make_input(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    return random.sample(range(n * 10), n)


def timed(func, data):
    start = time.perf_counter()
    result = func(data)
    return result, (time.perf_counter() - start) * 1000


def run_experiment(sizes=(100, 500, 1000, 2000, 3000, 4000, 5000)):
    random.seed(42)
    rows = []
    for kind in ("sorted", "reversed", "random"):
        for n in sizes:
            data = make_input(kind, n)
            (_, comps, shifts), t_ins = timed(insertion_sort, data)
            _, t_merge = timed(merge_sort, data)
            rows.append((kind, n, comps, shifts, t_ins, t_merge))
    return rows


def save_csv(header, rows):
    with open(HERE / "lecture1_results.csv", "w", newline="", encoding="utf-8") as f:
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
    plt.savefig(HERE / "lecture1_running_time_analysis.png", dpi=120)
    plt.close()


def main():
    rows = run_experiment()
    save_csv(["input", "n", "comparisons", "shifts", "insertion_ms", "merge_ms"], rows)
    worst = [r for r in rows if r[0] == "reversed"]
    ns = [r[1] for r in worst]
    series = {f"insertion ({kind})": [r[4] for r in rows if r[0] == kind]
              for kind in ("sorted", "random", "reversed")}
    series["merge (reversed)"] = [r[5] for r in worst]
    save_plot(ns, series, "n", "time (ms)", "Insertion Sort vs Merge Sort")
    print("Saved lecture1_results.csv and lecture1_running_time_analysis.png")


if __name__ == "__main__":
    main()
