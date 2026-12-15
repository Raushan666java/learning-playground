"""Sorting algorithms, written to be read.

Every function sorts a list in place, except `merge_sort`, which returns a new
list and leaves its input untouched. Each one returns the sorted list and is
checked by `test_sorting.py` against Python's own `sorted()`.

Run the tests:
    python -m pytest 03-dsa/06-sorting-searching/test_sorting.py -q

House rule: an algorithm you cannot explain in three sentences is an algorithm
you do not know. The docstring of each function is those three sentences.
"""

from __future__ import annotations

import random
from typing import TypeVar

T = TypeVar("T")


# ---------------------------------------------------------------- O(n^2) sorts


def insertion_sort(a: list[T]) -> list[T]:
    """Insertion sort. Stable, in place, O(n^2) worst, O(n) on sorted input.

    Invariant: a[0:i] is sorted. Take a[i], shift bigger elements right, drop it
    in the hole. This is how you sort a hand of cards.

    It beats merge sort on small or nearly-sorted lists, which is why real
    libraries switch to it below ~32 elements.
    """
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:  # strict `>` keeps it stable
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def selection_sort(a: list[T]) -> list[T]:
    """Selection sort. Unstable, in place, always O(n^2) comparisons.

    Invariant: a[0:i] holds the i smallest elements, in final position. Scan the
    rest for the minimum, swap it into place.

    Almost never the right choice: it does the same work on sorted input as on
    random input, and the long-range swap can reorder equal keys.
    """
    n = len(a)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
    return a


def bubble_sort(a: list[T]) -> list[T]:
    """Bubble sort with early exit. Stable, in place, O(n^2), O(n) if sorted.

    Invariant: after pass k, the k largest elements sit at the end. Swap
    neighbours that are out of order; if a pass makes no swaps, stop.

    Kept for teaching, not for use. It is the slowest of the three here.
    """
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:  # strict `>` keeps it stable
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a


# -------------------------------------------------------------- O(n log n) sorts


def merge_sort(a: list[T]) -> list[T]:
    """Merge sort. Stable, O(n log n) always, O(n) extra space.

    Split in half, sort each half, merge two sorted runs by repeatedly taking the
    smaller front element. Use `<=` on the comparison: on ties, take from the
    left run, and stability is preserved.
    """
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return _merge(left, right)


def _merge(left: list[T], right: list[T]) -> list[T]:
    out: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def quick_sort(
    a: list[T],
    *,
    rng: random.Random | None = None,
) -> list[T]:
    """Quick sort, 3-way partition, random pivot. In place, average O(n log n).

    Split the list into three parts: less than pivot, equal to pivot, greater
    than pivot. Recurse on the outer two; the middle is already finished.

    The 3-way split is not decoration. A plain 2-way partition puts every equal
    element on one side, so a list of identical values degrades to O(n^2). With
    the middle removed, duplicates cost one pass and never recur.

    Worst case is still O(n^2) on adversarial input; a random pivot makes that
    unlikely.
    """
    rng = rng or random  # type: ignore[assignment]
    _quick(a, 0, len(a) - 1, rng)
    return a


def _quick(a: list[T], lo: int, hi: int, rng: random.Random) -> None:
    while lo < hi:
        lt, gt = _partition3(a, lo, hi, rng)
        # Recurse into the smaller side first: caps stack depth at O(log n).
        if lt - lo < hi - gt:
            _quick(a, lo, lt - 1, rng)
            lo = gt + 1
        else:
            _quick(a, gt + 1, hi, rng)
            hi = lt - 1


def _partition3(a: list[T], lo: int, hi: int, rng: random.Random) -> tuple[int, int]:
    """Dutch national flag: returns (lt, gt) with a[lt:gt+1] all equal to pivot."""
    swap_at = rng.randint(lo, hi)
    a[lo], a[swap_at] = a[swap_at], a[lo]
    pivot = a[lo]
    lt = lo
    i = lo + 1
    gt = hi
    while i <= gt:
        if a[i] < pivot:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > pivot:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


def heap_sort(a: list[T]) -> list[T]:
    """Heap sort. Unstable, in place, O(n log n) always, no recursion.

    Build a max-heap, then repeatedly swap the root to the end and shrink the
    heap. The heap property is the invariant: every parent is >= its children.

    This is the answer to "sort in O(n log n) with O(1) extra space".
    """
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):
        _sift_down(a, start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _sift_down(a, 0, end)
    return a


def _sift_down(a: list[T], root: int, size: int) -> None:
    while True:
        child = 2 * root + 1
        if child >= size:
            return
        if child + 1 < size and a[child + 1] > a[child]:
            child += 1
        if a[root] >= a[child]:
            return
        a[root], a[child] = a[child], a[root]
        root = child


# --------------------------------------------------- beyond comparison sorting


def counting_sort(a: list[int]) -> list[int]:
    """Counting sort. Stable for equal keys, O(n + k), k = max - min + 1.

    Count how often each value appears, then rebuild the list in order. No
    comparisons at all, which is why it breaks the O(n log n) lower bound -- that
    bound only applies to comparison sorts.

    Only for small integer ranges. Sorting [1, 10**9] this way would allocate a
    billion counters.
    """
    if not a:
        return a
    low, high = min(a), max(a)
    counts = [0] * (high - low + 1)
    for value in a:
        counts[value - low] += 1
    i = 0
    for offset, count in enumerate(counts):
        for _ in range(count):
            a[i] = offset + low
            i += 1
    return a


ALGORITHMS = {
    "insertion": insertion_sort,
    "selection": selection_sort,
    "bubble": bubble_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "heap": heap_sort,
    "counting": counting_sort,
}


if __name__ == "__main__":
    sample = [5, 3, 8, 1, 2, 3]
    for name, fn in ALGORITHMS.items():
        data = [int(v) for v in sample]
        print(f"{name:<10} {fn(data)}")
    print(f"{'builtin':<10} {sorted(sample)}")
