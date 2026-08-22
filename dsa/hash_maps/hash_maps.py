# Hash Maps - 10 Essential Problems (Python)

# 1. Two Sum (LeetCode 1)
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i
    return []

# 2. Contains Duplicate (LeetCode 217)
def contains_duplicate(nums):
    return len(nums) != len(set(nums))

# 3. Single Number (LeetCode 136)
def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

# 4. Intersection of Two Arrays (LeetCode 349)
def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))

# 5. Happy Number (LeetCode 202)
def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1

# 6. Missing Number (LeetCode 268)
def missing_number(nums):
    return len(nums) * (len(nums) + 1) // 2 - sum(nums)

# 7. Top K Frequent Elements (LeetCode 347)
from collections import Counter
def top_k_frequent(nums, k):
    count = Counter(nums)
    return [x for x, _ in count.most_common(k)]

# 8. Longest Consecutive Sequence (LeetCode 128)
def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0
    for num in num_set:
        if num - 1 not in num_set:
            current = num
            streak = 1
            while current + 1 in num_set:
                current += 1
                streak += 1
            longest = max(longest, streak)
    return longest

# 9. Ransom Note (LeetCode 383)
def can_construct(ransom_note, magazine):
    count = Counter(magazine)
    for c in ransom_note:
        if count[c] <= 0:
            return False
        count[c] -= 1
    return True

# 10. Sort Characters by Frequency (LeetCode 451)
def frequency_sort(s):
    count = Counter(s)
    return ''.join(c * count[c] for c in sorted(count, key=count.get, reverse=True))

# Test
if __name__ == "__main__":
    print("Two Sum:", two_sum([2,7,11,15], 9))
    print("Contains Duplicate:", contains_duplicate([1,2,3,1]))
    print("Single Number:", single_number([4,1,2,1,2]))
    print("Top K:", top_k_frequent([1,1,1,2,2,3], 2))
    print("Longest Consecutive:", longest_consecutive([100,4,200,1,3,2]))
    print("Frequency Sort:", frequency_sort("tree"))
