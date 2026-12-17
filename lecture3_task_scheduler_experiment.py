"""المحاضرة 3: جدولة المهام بـ Max-Heap مقارنة بقائمة مرتبة."""
import random
import time
from dataclasses import dataclass
import csv
from pathlib import Path

HERE = Path(__file__).parent


@dataclass
class Task:
    name: str
    priority: int
    arrival: int = 0


class MaxHeap:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def _higher(self, i, j):
        a, b = self.items[i], self.items[j]
        # عند تساوي الأولوية: اللي وصل الأول يتنفذ الأول
        return (a.priority, -a.arrival) > (b.priority, -b.arrival)

    def _swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]

    def _sift_up(self, i):
        while i > 0 and self._higher(i, (i - 1) // 2):
            self._swap(i, (i - 1) // 2)
            i = (i - 1) // 2

    def _sift_down(self, i):
        n = len(self.items)
        while True:
            largest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and self._higher(child, largest):
                    largest = child
            if largest == i:
                return
            self._swap(i, largest)
            i = largest

    def insert(self, task):                      # O(log n)
        self.items.append(task)
        self._sift_up(len(self.items) - 1)

    def extract_max(self):                       # O(log n)
        if not self.items:
            raise IndexError("heap is empty")
        self._swap(0, len(self.items) - 1)
        task = self.items.pop()
        if self.items:
            self._sift_down(0)
        return task

    def increase_key(self, i, new_priority):     # O(log n)
        if new_priority < self.items[i].priority:
            raise ValueError("new priority is smaller than the current one")
        self.items[i].priority = new_priority
        self._sift_up(i)


def age_tasks(heap, now, max_wait=5, boost=1):
    """Aging: نرفع أولوية المهام اللي استنت كتير. المسح نفسه O(n)."""
    waiting = [t for t in heap.items if now - t.arrival > max_wait]
    for task in waiting:
        # مكان المهمة ممكن يتغير بعد كل تعديل، فبندور عليه من جديد
        index = next(i for i, t in enumerate(heap.items) if t is task)
        heap.increase_key(index, task.priority + boost)


def run_order(tasks, aging=False):
    heap = MaxHeap()
    for task in tasks:
        heap.insert(task)
    order, now = [], 0
    while heap:
        if aging:
            age_tasks(heap, now)
        order.append(heap.extract_max())
        now += 1
    return order


def sorted_list_order(tasks):
    """للمقارنة: قائمة بنعيد ترتيبها بعد كل إدخال."""
    queue = []
    for task in tasks:
        queue.append(task)
        queue.sort(key=lambda t: (t.priority, -t.arrival))
    return queue[::-1]


def save_csv(header, rows):
    with open(HERE / "lecture3_results.csv", "w", newline="", encoding="utf-8") as f:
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
    plt.savefig(HERE / "lecture3_running_time_analysis.png", dpi=120)
    plt.close()


def main():
    demo = [Task("A", 3, 0), Task("B", 9, 1), Task("C", 5, 2), Task("D", 7, 3)]
    print("Example:", " -> ".join(t.name for t in run_order(demo)))

    random.seed(10)
    rows = []
    for n in (250, 500, 1000, 2000, 3000):
        tasks = [Task(str(i), random.randint(1, 1000), i) for i in range(n)]
        row = [n]
        for func in (run_order, sorted_list_order):
            start = time.perf_counter()
            func(tasks)
            row.append(round((time.perf_counter() - start) * 1000, 3))
        rows.append(row)
        print(row)
    save_csv(["n", "heap_ms", "sorted_list_ms"], rows)
    save_plot([r[0] for r in rows],
              {"max-heap": [r[1] for r in rows],
               "sorted list": [r[2] for r in rows]},
              "number of tasks", "time (ms)", "Task Scheduler")


if __name__ == "__main__":
    main()
