"""Tests for sorting.py. Run: python -m pytest 03-dsa/06-sorting-searching/test_sorting.py -q

Each algorithm is checked against Python's own `sorted()`. That is the only
oracle you need: if your output differs from `sorted()` on random data, you have
a bug, and no amount of staring at the code changes that.
"""

from __future__ import annotations

import random

import pytest

from sorting import (
    ALGORITHMS,
    bubble_sort,
    counting_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)

COMPARISON_SORTS = [
    insertion_sort,
    selection_sort,
    bubble_sort,
    merge_sort,
    quick_sort,
    heap_sort,
]
STABLE_SORTS = [insertion_sort, bubble_sort, merge_sort]


class Item:
    """Sorts by `key` only, so stability is observable."""

    def __init__(self, key: int, tag: str) -> None:
        self.key = key
        self.tag = tag

    def __lt__(self, other: "Item") -> bool:
        return self.key < other.key

    def __le__(self, other: "Item") -> bool:
        return self.key <= other.key

    def __gt__(self, other: "Item") -> bool:
        return self.key > other.key

    def __ge__(self, other: "Item") -> bool:
        return self.key >= other.key

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Item) and self.key == other.key

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"Item({self.key}, {self.tag!r})"


# ------------------------------------------------------------------ correctness


@pytest.mark.parametrize("sort_fn", COMPARISON_SORTS, ids=lambda f: f.__name__)
@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [2, 1],
        [1, 2],
        [3, 3, 3],
        [5, 3, 8, 1, 2, 3],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [-5, -1, -3, 0, 2],
        [0, -1, 0, 1, -1],
    ],
    ids=repr,
)
def test_matches_builtin(sort_fn, data: list[int]) -> None:
    assert sort_fn(list(data)) == sorted(data)


@pytest.mark.parametrize("sort_fn", COMPARISON_SORTS, ids=lambda f: f.__name__)
def test_random_lists(sort_fn) -> None:
    rng = random.Random(42)
    for _ in range(50):
        data = [rng.randint(-100, 100) for _ in range(rng.randint(0, 60))]
        assert sort_fn(list(data)) == sorted(data)


@pytest.mark.parametrize("sort_fn", COMPARISON_SORTS, ids=lambda f: f.__name__)
def test_already_sorted_and_reversed(sort_fn) -> None:
    ascending = list(range(200))
    descending = list(range(199, -1, -1))
    assert sort_fn(list(ascending)) == ascending
    assert sort_fn(list(descending)) == ascending


@pytest.mark.parametrize("sort_fn", COMPARISON_SORTS, ids=lambda f: f.__name__)
def test_does_not_drop_or_duplicate(sort_fn) -> None:
    data = [4, 4, 1, 2, 1, 9, 0, 0]
    result = sort_fn(list(data))
    assert len(result) == len(data)
    assert sorted(result) == sorted(data)


# -------------------------------------------------------------------- stability


@pytest.mark.parametrize("sort_fn", STABLE_SORTS, ids=lambda f: f.__name__)
def test_stable_sort_keeps_order_of_equal_keys(sort_fn) -> None:
    items = [Item(2, "a"), Item(1, "b"), Item(2, "c"), Item(1, "d")]
    result = sort_fn(list(items))
    assert [i.tag for i in result] == ["b", "d", "a", "c"]


def test_selection_sort_is_unstable() -> None:
    # Long-range swaps move equal keys past each other. This test documents the
    # behavior; it is not a bug in the implementation.
    items = [Item(2, "a"), Item(2, "b"), Item(1, "c")]
    result = selection_sort(list(items))
    assert [i.tag for i in result] == ["c", "b", "a"]


# ------------------------------------------------------------- in-place contracts


def test_merge_sort_returns_new_list_and_leaves_input_alone() -> None:
    data = [3, 1, 2]
    result = merge_sort(data)
    assert result == [1, 2, 3]
    assert data == [3, 1, 2], "merge sort must not mutate its input"


@pytest.mark.parametrize("sort_fn", COMPARISON_SORTS, ids=lambda f: f.__name__)
def test_sorts_in_place_except_merge(sort_fn) -> None:
    data = [3, 1, 2]
    result = sort_fn(data)
    if sort_fn is merge_sort:
        assert data == [3, 1, 2]
    else:
        assert data == [1, 2, 3]
        assert result is data


# ------------------------------------------------------------ regression tests


def test_quick_sort_survives_all_equal_values() -> None:
    """A 2-way partition turns this into O(n^2). The 3-way split keeps it linear."""
    data = [1] * 50_000
    assert quick_sort(data) == [1] * 50_000


def test_quick_sort_survives_many_duplicates() -> None:
    data = [5] * 30_000 + list(range(5_000))
    assert quick_sort(data) == sorted(data)


# --------------------------------------------------------------- counting sort

@pytest.mark.parametrize(
    "data",
    [[], [0], [1, 0], [4, 2, 2, 8, 3, 3, 1], [-3, -1, -2], [7, 7, 7]],
    ids=repr,
)
def test_counting_sort(data: list[int]) -> None:
    assert counting_sort(list(data)) == sorted(data)


def test_counting_sort_handles_negative_range() -> None:
    assert counting_sort([3, -2, 0, -2]) == [-2, -2, 0, 3]


# ------------------------------------------------------------------ registry


def test_registry_names_match_functions() -> None:
    for name, fn in ALGORITHMS.items():
        assert fn.__name__ == f"{name}_sort", name
