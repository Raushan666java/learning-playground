"""Day 1 - Problem #5: Subarray Sum Equals K (LeetCode 560)

Count how many CONTINUOUS subarrays add up to k.

    nums = [1, 1, 1],  k = 2   ->  2
    (the subarrays [1,1] starting at index 0 and index 1)

Naive is O(n^2). The smart version is prefix-sum + hash map, O(n).

Your job: read the walk-through, then RE-WRITE this file from memory in
tomorrow's 00:00-00:05 re-solve slot.
"""

from collections import defaultdict


def subarray_sum(nums, k):
    # counts[total] = how many times a running sum of `total` has been seen
    counts = defaultdict(int)
    counts[0] = 1  # the empty prefix, so subarrays starting at index 0 are counted

    total = 0
    answer = 0

    for n in nums:
        total += n                 # running prefix sum

        # if a previous prefix was (total - k), then the numbers between
        # them add up to exactly k
        answer += counts[total - k]

        counts[total] += 1         # remember this prefix for later

    return answer


if __name__ == "__main__":
    print(subarray_sum([1, 1, 1], 2))            # 2
    print(subarray_sum([1, 2, 3], 3))            # 2   ([1,2] and [3])
    print(subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7))  # 4
    print(subarray_sum([1], 1))                  # 1
    print(subarray_sum([], 5))                   # 0
