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

---

## Part 3: Interview Questions (30 minutes)

### Q1: What is prefix sum?
**Answer:** Cumulative sum array where prefix[i] = sum of elements from 0 to i.

### Q2: When to use prefix sum?
**Answer:** When you need to answer multiple range sum queries.

### Q3: What is Kadane's algorithm?
**Answer:** Dynamic programming approach to find maximum subarray sum in O(n).

### Q4: How to handle negative numbers in Kadane's?
**Answer:** Use max_current = max(nums[i], max_current + nums[i]).

### Q5: What is the difference between maximum subarray and maximum product?
**Answer:** Product can overflow, and negative numbers can become positive when multiplied.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Running Sum (Easy) ✅
2. Range Sum Query (Medium) ✅
3. Maximum Subarray (Medium) ✅
4. Maximum Product Subarray (Medium) ✅
5. Subarray Sum Equals K (Medium) ✅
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
- 5 problems solved

Key Takeaways:
- Prefix sum enables O(1) range queries
- Kadane's finds max subarray in O(n)
- Use hash map with prefix sum for count problems
```
