

# PROBLEM 1 — Two Sum (Easy)
nums = [2, 7, 11, 15]
target = 9
# Return the INDICES of the two numbers that add to target → ?
# Solve independently: write the dict-based solution, run it, tell me:
# 1. The result
# 2. Your code
# 3. Time complexity
# Take your time — post when ready.

# solution

def two_sum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

print(two_sum(nums, target))