# Pattern: Hash Map
# Problem: Two Sum (LeetCode 1)

def two_sum_brute(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i
    return []

print(two_sum_brute([2, 7, 11, 15], 9))  # [0, 1]
print(two_sum([2, 7, 11, 15], 9))        # [0, 1]
