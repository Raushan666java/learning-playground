"""Day 1 - Problem #4: Rotate Array (LeetCode 189)

Rotate the array to the RIGHT by k steps, in O(n) time and O(1) space.

    [1,2,3,4,5,6,7], k = 3  ->  [5,6,7,1,2,3,4]

The trick: three reversals.
    1. reverse the WHOLE array
    2. reverse the FIRST k elements
    3. reverse the REST

Your job: read the walk-through, then RE-WRITE this file from memory in
tomorrow's 00:00-00:05 re-solve slot. That re-solve is what makes it stick.
"""


def reverse(nums, start, end):
    """In-place reverse of nums[start:end+1] using two pointers."""
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1


def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k %= n                      # k=7 on a 5-item array is the same as k=2
    if k == 0:
        return nums             # nothing to do

    reverse(nums, 0, n - 1)          # 1. reverse everything
    reverse(nums, 0, k - 1)          # 2. fix the first k (the ones that wrapped)
    reverse(nums, k, n - 1)          # 3. fix the rest
    return nums


if __name__ == "__main__":
    print(rotate([1, 2, 3, 4, 5, 6, 7], 3))   # [5, 6, 7, 1, 2, 3, 4]
    print(rotate([1, 2, 3], 3))               # [1, 2, 3]   (k == n = no change)
    print(rotate([1, 2, 3], 0))               # [1, 2, 3]
    print(rotate([1, 2, 3, 4], 2))            # [3, 4, 1, 2]
    print(rotate([], 3))                      # []
