# Day 4 — Prefix Sum + Kadane's Algorithm

---

## Learning Objectives
- Master Prefix Sum technique
- Learn Kadane's algorithm variations
- Practice with 5 problems

---

## Part 1: Prefix Sum (1 hour)

### What is Prefix Sum?
```
Prefix sum array stores cumulative sum

arr:     [1, 2, 3, 4, 5]
prefix:  [1, 3, 6, 10, 15]

prefix[i] = arr[0] + arr[1] + ... + arr[i]
```

### Why Use Prefix Sum?
```
Range sum query: O(1) after O(n) preprocessing

Without prefix sum: O(n) per query
With prefix sum: O(1) per query
```

### Template
```python
def prefix_sum(arr):
    prefix = [0] * (len(arr) + 1)
    
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    
    return prefix

# Range sum from index i to j
def range_sum(prefix, i, j):
    return prefix[j + 1] - prefix[i]
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Running Sum of 1d Array
```
Calculate running sum of array.

Input: nums = [1, 2, 3, 4]
Output: [1, 3, 6, 10]
```

**Solution O(n)**
```python
def running_sum(nums):
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums

# Test
print(running_sum([1, 2, 3, 4]))  # [1, 3, 6, 10]
```

### Problem 2: Range Sum Query
```
Given array, answer multiple range sum queries.

Input: nums = [-2, 0, 3, -5, 2, -1]
query(0, 2) → 1
query(2, 5) → -1
```

**Solution O(n) preprocessing, O(1) per query**
```python
class NumArray:
    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            self.prefix[i + 1] = self.prefix[i] + nums[i]
    
    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

# Test
arr = NumArray([-2, 0, 3, -5, 2, -1])
print(arr.sumRange(0, 2))  # 1
print(arr.sumRange(2, 5))  # -1
```

### Problem 3: Maximum Subarray (Kadane's Algorithm)
```
Find contiguous subarray with largest sum.

Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6 (subarray [4, -1, 2, 1])
```

**Solution O(n)**
```python
def max_subarray(nums):
    max_current = nums[0]
    max_global = nums[0]
    
    for i in range(1, len(nums)):
        max_current = max(nums[i], max_current + nums[i])
        if max_current > max_global:
            max_global = max_current
    
    return max_global

# Test
print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

### Problem 4: Maximum Product Subarray
```
Find contiguous subarray with largest product.

Input: nums = [2, 3, -2, 4]
Output: 6
```

**Solution O(n)**
```python
def max_product(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] < 0:
            max_product, min_product = min_product, max_product
        
        max_product = max(nums[i], max_product * nums[i])
        min_product = min(nums[i], min_product * nums[i])
        
        result = max(result, max_product)
    
    return result

# Test
print(max_product([2, 3, -2, 4]))  # 6
print(max_product([-2, 0, -1]))    # 0
```

### Problem 5: Subarray Sum Equals K
```
Find number of subarrays with sum equal to k.

Input: nums = [1, 1, 1], k = 2
Output: 2
```

**Solution O(n)**
```python
def subarray_sum(nums, k):
    count = 0
    prefix_sum = 0
    seen = {0: 1}
    
    for num in nums:
        prefix_sum += num
        
        if prefix_sum - k in seen:
            count += seen[prefix_sum - k]
        
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    
    return count

# Test
print(subarray_sum([1, 1, 1], 2))  # 2
print(subarray_sum([1, 2, 3], 3))  # 2
```

### Problem 6: Subarray Sums Divisible by K
```
Find number of subarrays whose sum is divisible by k.

Input: nums = [4, 5, 0, -2, -3, 1], k = 5
Output: 7
```

**Solution O(n)**
```python
def subarrays_div_by_k(nums, k):
    remainder_count = {0: 1}
    prefix_sum = 0
    count = 0
    
    for num in nums:
        prefix_sum += num
        remainder = prefix_sum % k
        count += remainder_count.get(remainder, 0)
        remainder_count[remainder] = remainder_count.get(remainder, 0) + 1
    
    return count

print(subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5))  # 7
```

### Problem 7: Find Pivot Index
```
Find index where sum of left equals sum of right.

Input: nums = [1, 7, 3, 6, 5, 6]
Output: 3 (left=[1,7,3]=11, right=[5,6]=11)
```

**Solution O(n)**
```python
def pivot_index(nums):
    total = sum(nums)
    left_sum = 0
    
    for i in range(len(nums)):
        if left_sum == total - left_sum - nums[i]:
            return i
        left_sum += nums[i]
    
    return -1

print(pivot_index([1, 7, 3, 6, 5, 6]))  # 3
```

### Problem 8: Maximum Subarray with Handle All-Negative
```
Kadane's must handle all-negative arrays correctly.

Input: nums = [-3, -1, -2]
Output: -1
```

**Solution O(n)**
```python
def max_subarray_handle_negative(nums):
    max_current = nums[0]
    max_global = nums[0]
    
    for i in range(1, len(nums)):
        max_current = max(nums[i], max_current + nums[i])
        max_global = max(max_global, max_current)
    
    return max_global

print(max_subarray_handle_negative([-3, -1, -2]))  # -1
```

### Problem 9: Product of Array Except Self
```
Return array where output[i] = product of all except nums[i], without division.

Input: nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]
```

**Solution O(n)**
```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    
    # left pass: product of everything left of i
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    
    # right pass: multiply by everything right of i
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    
    return result

print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
```

### Problem 10: Continuous Subarray Sum (Multiple of K)
```
Check if there's a subarray of length >= 2 whose sum is multiple of k.

Input: nums = [23, 2, 4, 6, 7], k = 6
Output: True ([2, 4])
```

**Solution O(n)**
```python
def check_subarray_sum(nums, k):
    remainder_map = {0: -1}
    prefix_sum = 0
    
    for i in range(len(nums)):
        prefix_sum += nums[i]
        if k != 0:
            prefix_sum %= k
        if prefix_sum in remainder_map:
            if i - remainder_map[prefix_sum] > 1:
                return True
        else:
            remainder_map[prefix_sum] = i
    
    return False

print(check_subarray_sum([23, 2, 4, 6, 7], 6))  # True
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Off-by-one in prefix array
# prefix length should be n+1, not n
def wrong_prefix(arr):
    prefix = [0] * len(arr)  # Too short!
    for i in range(len(arr)):
        prefix[i] = prefix[i-1] + arr[i]  # Index -1 issue
    
# ✅ Correct
def correct_prefix(arr):
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]

# ❌ Mistake 2: Kadane's with all-negative input
def wrong_kadane(nums):
    max_current = 0  # Wrong! initialize with nums[0]
    max_global = 0
    ...

# ✅ Correct: initialize with nums[0]

# ❌ Mistake 3: Forgetting remainder_map={0:1} for count problems
# {0:1} handles subarrays starting at index 0

# ❌ Mistake 4: Using division for "product except self"
# Can't use division (division by zero, and interviewer disallows)

# ❌ Mistake 5: Negative remainders in Python
# Python % always returns non-negative, but always normalize anyway
# remainder = prefix_sum % k  # Python handles negative correctly

# ❌ Mistake 6: Modifying array while using it
# Kadane's must be careful not to mutate nums if original needed
```

---

## Part 4: When to Use Prefix Sum vs Kadane's

```
✅ PREFIX SUM when:
- Multiple range sum queries
- Subarray sum equals/exactly k
- Subarray count problems
- 2D range sums (matrix)

✅ KADANE'S when:
- Max/min subarray sum
- Max product subarray
- Single pass tracking

❌ DON'T use prefix sum when:
- Need to find min/max in subarray (not sum)
- Array is being updated (need segment tree/Fenwick)
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: What is prefix sum?
**Answer:** Cumulative sum array where prefix[i] = sum of elements from 0 to i. Enables O(1) range query.

### Q2: When to use prefix sum?
**Answer:** When you need to answer multiple range sum queries efficiently, or count subarrays with a given sum.

### Q3: What is Kadane's algorithm?
**Answer:** DP approach to find maximum subarray sum in O(n). At each index, decide whether to extend current subarray or start fresh.

### Q4: How to handle negative numbers in Kadane's?
**Answer:** Use `max_current = max(nums[i], max_current + nums[i])`, which lets a very negative contiguous sum be reset.

### Q5: Difference between maximum subarray and maximum product?
**Answer:** Product needs tracking both min and max (a negative × negative = positive), and must handle zeros. Subarray sum only tracks one value.

### Q6: How to count subarrays with sum exactly k?
**Answer:** Track prefix sum + hash map of seen prefix sums. For each prefix, look up prefix - k.

### Q7: Explain "Product of Array Except Self" without division
**Answer:** Two passes: left pass accumulates products to the left, right pass multiplies by products to the right.

### Q8: How to find pivot index?
**Answer:** Use total sum and running left sum. If left_sum == total - left_sum - nums[i], current index is pivot.

### Q9: What if prefix sum has large numbers — overflow?
**Answer:** Python ints are unbounded. In other languages, use modulo carefully or big integers.

### Q10: Difference between 1D and 2D prefix sum?
**Answer:** 2D uses inclusion-exclusion: sum(r1,r2,c1,c2) via a precomputed 2D prefix matrix.

---

## Part 6: 20+ Practice Problems

```
Easy:
1. Running sum of 1d array (LC 1480)
2. Find pivot index (LC 724)
3. Range sum query - immutable (LC 303)
4. Binary subarrays with sum (LC 930)
5. Maximum average subarray (LC 643)

Medium:
6. Maximum subarray (LC 53)
7. Maximum product subarray (LC 152)
8. Subarray sum equals K (LC 560)
9. Product of array except self (LC 238)
10. Subarray sums divisible by K (LC 974)
11. Continuous subarray sum (LC 523)
12. Minimum size subarray sum (LC 209)
13. Make sum divisible by P (LC 1590)
14. Number of ways to split array (LC 2270)
15. Two sum II (LC 167)

Hard:
16. Subarray with given XOR (GFG)
17. Maximum sum circular subarray (LC 918)
18. Range sum query 2D - immutable (LC 304)
19. Subarray min/max product
20. Prefix sum with window + Kadane' combination
```

---

## Part 7: Template Cheat Sheet

```python
# PREFIX SUM BUILD
def build_prefix(arr):
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix

# RANGE SUM
def range_sum(prefix, i, j):
    return prefix[j + 1] - prefix[i]

# KADANE'S (max subarray)
def kadane(nums):
    cur = best = nums[0]
    for i in range(1, len(nums)):
        cur = max(nums[i], cur + nums[i])
        best = max(best, cur)
    return best

# KADANE'S with indices
def kadane_indices(nums):
    cur = best = nums[0]
    start = end = s = 0
    for i in range(1, len(nums)):
        if nums[i] > cur + nums[i]:
            cur = nums[i]
            s = i
        else:
            cur += nums[i]
        if cur > best:
            best = cur
            start, end = s, i
    return best, start, end

# MAX PRODUCT (track min too)
def max_product(nums):
    cur_max = cur_min = best = nums[0]
    for i in range(1, len(nums)):
        if nums[i] < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(nums[i], cur_max * nums[i])
        cur_min = min(nums[i], cur_min * nums[i])
        best = max(best, cur_max)
    return best

# COUNT SUBARRAYS WITH SUM K
def count_subarray_sum(nums, k):
    seen = {0: 1}
    prefix = count = 0
    for num in nums:
        prefix += num
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count
```

---

## Part 8: Daily Practice (30 minutes)

### Today's Problems
```
1. Running Sum (Easy) ✅
2. Range Sum Query (Medium) ✅
3. Maximum Subarray (Medium) ✅
4. Maximum Product Subarray (Medium) ✅
5. Subarray Sum Equals K (Medium) ✅
6. Subarrays Divisible by K (Medium) ✅
7. Find Pivot Index (Easy) ✅
8. Max Subarray (All-Negative) (Easy) ✅
9. Product Except Self (Medium) ✅
10. Continuous Subarray Sum (Medium) ✅
```

### Tomorrow's Preview
```
Day 5: Strings Basics
- String manipulation
- Reverse string
- Valid palindrome
- Anagram check
- String compression
```

---

## Summary

```
Today's Topics:
- Prefix sum technique
- Kadane's algorithm
- 10 problems solved
- Common mistakes and templates

Key Takeaways:
- Prefix sum enables O(1) range queries
- Kadane's finds max subarray in O(n)
- Use hash map with prefix sum for count problems
- Track min AND max for product problems
- Initialize Kadane's with nums[0], not 0
```
