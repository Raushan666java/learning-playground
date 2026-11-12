"""Time every sort on the same data. Run: python benchmark.py

Numbers on your machine will differ; the ratios are the lesson.
"""

from __future__ import annotations

import random
import time
from collections.abc import Callable

from sorting import (
    bubble_sort,
    counting_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)

Sort = Callable[[list[int]], list[int]]

QUADRATIC: list[tuple[str, Sort]] = [
    ("insertion", insertion_sort),
    ("selection", selection_sort),
    ("bubble", bubble_sort),
]

LINEARITHMIC: list[tuple[str, Sort]] = [
    ("merge", merge_sort),
    ("quick", quick_sort),
    ("heap", heap_sort),
    ("builtin", sorted),
]


def time_it(fn: Sort, data: list[int]) -> tuple[float, list[int]]:
    work = list(data)
    start = time.perf_counter()
    result = fn(work)
    return (time.perf_counter() - start) * 1000, result


def run(label: str, sorts: list[tuple[str, Sort]], data: list[int]) -> None:
    expected = sorted(data)
    print(f"\n{label}: n = {len(data):,} random ints")
    print(f"{'algorithm':<12}{'ms':>10}  correct")
    print("-" * 32)
    for name, fn in sorts:
        ms, result = time_it(fn, data)
        print(f"{name:<12}{ms:>10.2f}  {'yes' if result == expected else 'NO'}")


def main() -> None:
    rng = random.Random(7)
    run("small", QUADRATIC, [rng.randint(0, 10_000) for _ in range(1_000)])
    run("small", LINEARITHMIC, [rng.randint(0, 10_000) for _ in range(1_000)])
    run("large", LINEARITHMIC, [rng.randint(0, 10_000_000) for _ in range(200_000)])

    sample = [rng.randint(0, 1_000) for _ in range(200_000)]
    ms, result = time_it(counting_sort, sample)
    print(f"\ncounting sort: n = {len(sample):,}, values 0..1,000")
    print(f"{'algorithm':<12}{'ms':>10}  correct")
    print("-" * 32)
    print(f"{'counting':<12}{ms:>10.2f}  {'yes' if result == sorted(sample) else 'NO'}")

    print("\ninsertion sort on already-sorted data is O(n), not O(n^2):")
    ascending = list(range(2_000))
    for label, dataset in (("sorted", ascending), ("reversed", ascending[::-1])):
        ms, _ = time_it(insertion_sort, dataset)
        print(f"  {label:<10}{ms:>8.2f} ms")

    print("\nall-equal data: a 2-way partition degrades to O(n^2) here.")
    print("The 3-way split removes the equal block in one pass, so this stays fast:")
    equal = [1] * 200_000
    for name in ("quick", "merge"):
        fn = quick_sort if name == "quick" else merge_sort
        ms, _ = time_it(fn, equal)
        print(f"  {name:<10}{ms:>8.2f} ms")


if __name__ == "__main__":
    main()
