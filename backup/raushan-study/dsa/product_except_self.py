"""Day 1 - Problem #3: Product of Array Except Self (LeetCode 238)

Target: O(n) time, O(1) extra space, and NO division.

The idea in two lines:
  1. left pass  -> result[i] = product of everything to the LEFT of i
  2. right pass -> result[i] *= product of everything to the RIGHT of i

Your job: read the walk-through, then RE-WRITE this file from memory tomorrow
(the 00:00-00:05 re-solve slot). That re-solve is what makes it stick.
"""


def product_except_self(nums):
    # --- pass 1: prefix products (left side) ---
    result = [1] * len(nums)
    for i in range(1, len(nums)):
        result[i] = result[i - 1] * nums[i - 1]

    # --- pass 2: fold in suffix products (right side) ---
    # suffix = product of everything to the right of i
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] = result[i] * suffix
        suffix = suffix * nums[i]

    return result


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))          # [24, 12, 8, 6]
    print(product_except_self([-1, 1, 0, -3, 3]))     # [0, 0, 9, 0, 0]
    print(product_except_self([2, 3]))                 # [3, 2]
