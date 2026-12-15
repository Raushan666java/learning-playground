"""Day 2 - Problem #6: Move Zeroes (LeetCode 283)

Move all zeroes to the end while preserving the order of non-zero values.
Must be O(n) time and O(1) extra space.

    [0, 1, 0, 3, 12]  ->  [1, 3, 12, 0, 0]

Why the naive version fails:
swapping each zero with its neighbour scrambles the non-zero order, because
a zero jumps *ahead* of values it should stay behind.

    [0, 1, 0, 3, 12]
     swap 0<->1  ->  [1, 0, 0, 3, 12]
     swap 0<->0  ->  no change
     swap 0<->3  ->  [1, 3, 0, 0, 12]
                        ^ 3 jumped ahead of the second zero's slot

Re-solve this file from memory in tomorrow's 00:00-00:05 slot.
"""

from typing import List


def move_zeroes(nums: List[int]) -> List[int]:
    """Compact non-zero values forward, then zero the tail."""
    dest = 0
    for src in range(len(nums)):
        if nums[src] != 0:
            nums[dest] = nums[src]
            dest += 1

    # Anything from dest onward was never written, so it must be zeroed.
    for i in range(dest, len(nums)):
        nums[i] = 0

    return nums


def move_zeroes_swap(nums: List[int]) -> List[int]:
    """Same result, one write per element, but swaps even when dest == src."""
    dest = 0
    for src in range(len(nums)):
        if nums[src] != 0:
            nums[dest], nums[src] = nums[src], nums[dest]
            dest += 1
    return nums


if __name__ == "__main__":
    cases = [
        [0, 1, 0, 3, 12],
        [4, 0, 5, 0, 0, 1],
        [0, 0, 1, 2],
        [0],
        [],
        [1, 2, 3],
    ]
    for case in cases:
        a = list(case)
        print(f"{str(case):24s} -> {move_zeroes(a)}")

    # order must be preserved, not just the counts
    print("\norder preserved:",
          move_zeroes([4, 0, 5, 0, 0, 1]) == [4, 5, 1, 0, 0, 0])
    print("swap variant agrees:",
          move_zeroes_swap([4, 0, 5, 0, 0, 1]) == move_zeroes([4, 0, 5, 0, 0, 1]))