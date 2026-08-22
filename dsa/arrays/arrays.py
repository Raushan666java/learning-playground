# Arrays - 15 Essential Problems (Python)

# 1. Two Sum (LeetCode 1)
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i
    return []

# 2. Maximum Subarray (LeetCode 53) - Kadane's Algorithm
def max_subarray(nums):
    max_sum = curr_sum = nums[0]
    for num in nums[1:]:
        curr_sum = max(num, curr_sum + num)
        max_sum = max(max_sum, curr_sum)
    return max_sum

# 3. Product of Array Except Self (LeetCode 238)
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result

# 4. Three Sum (LeetCode 15)
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
    return result

# 5. Rotate Array (LeetCode 189)
def rotate_array(nums, k):
    k %= len(nums)
    nums[:] = nums[-k:] + nums[:-k]

# 6. Maximum Product Subarray (LeetCode 152)
def max_product(nums):
    result = max_val = min_val = nums[0]
    for num in nums[1:]:
        candidates = (num, max_val * num, min_val * num)
        max_val, min_val = max(candidates), min(candidates)
        result = max(result, max_val)
    return result

# 7. Subarray Sum Equals K (LeetCode 560)
def subarray_sum_k(nums, k):
    count = 0
    prefix_sum = 0
    seen = {0: 1}
    for num in nums:
        prefix_sum += num
        if prefix_sum - k in seen:
            count += seen[prefix_sum - k]
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    return count

# 8. Pascal's Triangle (LeetCode 118)
def pascals_triangle(num_rows):
    triangle = []
    for i in range(num_rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle

# 9. Majority Element (LeetCode 169)
def majority_element(nums):
    count = 0
    candidate = None
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate

# 10. Contains Duplicate (LeetCode 217)
def contains_duplicate(nums):
    return len(nums) != len(set(nums))

# 11. Missing Number (LeetCode 268)
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

# 12. Move Zeroes (LeetCode 283)
def move_zeroes(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

# 13. Find All Duplicates (LeetCode 442)
def find_duplicates(nums):
    result = []
    for num in nums:
        idx = abs(num) - 1
        if nums[idx] < 0:
            result.append(abs(num))
        nums[idx] = -nums[idx]
    return result

# 14. Subarray Sums Divisible by K (LeetCode 974)
def subarrays_div_by_k(nums, k):
    count = 0
    prefix_sum = 0
    seen = {0: 1}
    for num in nums:
        prefix_sum += num
        mod = prefix_sum % k
        if mod < 0:
            mod += k
        if mod in seen:
            count += seen[mod]
        seen[mod] = seen.get(mod, 0) + 1
    return count

# 15. First Missing Positive (LeetCode 41)
def first_missing_positive(nums):
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1

# Test all functions
if __name__ == "__main__":
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Max Subarray:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print("Product Except Self:", product_except_self([1, 2, 3, 4]))
    print("Three Sum:", three_sum([-1, 0, 1, 2, -1, -4]))
    print("Majority Element:", majority_element([3, 2, 3]))
    print("Contains Duplicate:", contains_duplicate([1, 2, 3, 1]))
    print("Missing Number:", missing_number([3, 0, 1]))
    print("Pascal's Triangle:", pascals_triangle(5))
