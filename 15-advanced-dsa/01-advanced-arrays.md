# Advanced Arrays (20 Problems)

---

## Learning Objectives
- Solve 20 advanced array problems (Easy → Hard)
- Master two-pointer, prefix sum, sliding window, cyclic sort, monotonic deque
- Practice full interview-style problem solving under time pressure

---

## Problem List

### Easy (5 Problems)
```
1. Two Sum (LeetCode 1)
2. Best Time to Buy and Sell Stock (121)
3. Contains Duplicate (217)
4. Max Consecutive Ones (485)
5. Find the Difference (389)
```

### Medium (10 Problems)
```
6.  3Sum (15)
7.  Container With Most Water (11)
8.  Product of Array Except Self (238)
9.  Maximum Subarray (53)
10. Merge Intervals (56)
11. Next Permutation (31)
12. Spiral Matrix (54)
13. Rotate Image (48)
14. Set Matrix Zeroes (73)
15. Pascal's Triangle (118)
```

### Hard (5 Problems)
```
16. Trapping Rain Water (42)
17. First Missing Positive (41)
18. Maximum Product Subarray (152)
19. Median of Two Sorted Arrays (4)
20. Sliding Window Maximum (239)
```

---

## Solutions

### Problem 1: Two Sum (Easy)
```
Given array and target, return indices of two numbers that add to target.

Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

**Solution O(n)**
```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

---

### Problem 2: Best Time to Buy and Sell Stock (Easy)
```
Find max profit buying once and selling once.

Input: prices = [7,1,5,3,6,4]
Output: 5 (buy=1, sell=6)
```

**Solution O(n)**
```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    for p in prices:
        min_price = min(min_price, p)
        max_profit = max(max_profit, p - min_price)
    return max_profit
```

---

### Problem 3: Contains Duplicate (Easy)
```
Check if array contains duplicate.

Input: nums = [1,2,3,1]
Output: True
```

**Solution O(n)**
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))
```

---

### Problem 4: Max Consecutive Ones (Easy)
```
Max consecutive 1s in binary array.

Input: nums = [1,1,0,1,1,1]
Output: 3
```

**Solution O(n)**
```python
def find_max_consecutive_ones(nums):
    count = max_count = 0
    for n in nums:
        if n == 1:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0
    return max_count
```

---

### Problem 5: Find the Difference (Easy)
```
String t has all chars of s plus one extra. Find the extra char.

Input: s = "abcd", t = "abcde"
Output: "e"
```

**Solution O(n)**
```python
def find_the_difference(s, t):
    result = 0
    for c in s + t:
        result ^= ord(c)
    return chr(result)
```

---

### Problem 6: 3Sum (Medium)
```
Find all unique triplets that sum to zero.

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
```

**Solution O(n²)**
```python
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s < 0:
                lo += 1
            elif s > 0:
                hi -= 1
            else:
                result.append([nums[i], nums[lo], nums[hi]])
                while lo < hi and nums[lo] == nums[lo + 1]:
                    lo += 1
                while lo < hi and nums[hi] == nums[hi - 1]:
                    hi -= 1
                lo += 1
                hi -= 1
    return result
```

---

### Problem 7: Container With Most Water (Medium)
```
Find two lines that form a container holding most water.

Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
```

**Solution O(n)**
```python
def max_area(height):
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        water = (right - left) * min(height[left], height[right])
        max_water = max(max_water, water)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_water
```

---

### Problem 8: Product of Array Except Self (Medium)
```
Return array where result[i] = product of all except nums[i], without division.

Input: nums = [1,2,3,4]
Output: [24,12,8,6]
```

**Solution O(n)**
```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result
```

---

### Problem 9: Maximum Subarray (Medium)
```
Find contiguous subarray with largest sum.

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
```

**Solution O(n)**
```python
def max_subarray(nums):
    cur = best = nums[0]
    for i in range(1, len(nums)):
        cur = max(nums[i], cur + nums[i])
        best = max(best, cur)
    return best
```

---

### Problem 10: Merge Intervals (Medium)
```
Merge all overlapping intervals.

Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

**Solution O(n log n)**
```python
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

---

### Problem 11: Next Permutation (Medium)
```
Find next lexicographically greater permutation.

Input: nums = [1,2,3]
Output: [1,3,2]
```

**Solution O(n)**
```python
def next_permutation(nums):
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    nums[i + 1:] = reversed(nums[i + 1:])
    return nums
```

---

### Problem 12: Spiral Matrix (Medium)
```
Return all elements in spiral order.

Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Solution O(m×n)**
```python
def spiral_order(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)           # top row
        if matrix and matrix[0]:          # right column
            for row in matrix:
                result.append(row.pop())
        if matrix:                        # bottom row
            result += matrix.pop()[::-1]
        if matrix and matrix[0]:          # left column
            for row in matrix[::-1]:
                result.append(row.pop(0))
    return result
```

---

### Problem 13: Rotate Image (Medium)
```
Rotate 90 degrees in-place.

Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]
```

**Solution O(n²) — transpose + reverse**
```python
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
```

---

### Problem 14: Set Matrix Zeroes (Medium)
```
If an element is 0, set its entire row and column to 0.

Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
```

**Solution O(m×n) in-place**
```python
def set_zeroes(matrix):
    m, n = len(matrix), len(matrix[0])
    first_row = any(matrix[0][j] == 0 for j in range(n))
    first_col = any(matrix[i][0] == 0 for i in range(m))
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = matrix[0][j] = 0
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if first_row:
        for j in range(n):
            matrix[0][j] = 0
    if first_col:
        for i in range(m):
            matrix[i][0] = 0
```

---

### Problem 15: Pascal's Triangle (Medium)
```
Generate first numRows of Pascal's triangle.

Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**Solution O(numRows²)**
```python
def generate(num_rows):
    triangle = []
    for i in range(num_rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle
```

---

### Problem 16: Trapping Rain Water (Hard)
```
Calculate water trapped between bars.

Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

**Solution O(n) — two pointers**
```python
def trap(height):
    if not height:
        return 0
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    return water
```

---

### Problem 17: First Missing Positive (Hard)
```
Find smallest missing positive integer in O(n) time, O(1) space.

Input: nums = [3,4,-1,1]
Output: 2
```

**Solution O(n) — cyclic sort**
```python
def first_missing_positive(nums):
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1
```

---

### Problem 18: Maximum Product Subarray (Hard)
```
Find contiguous subarray with largest product.

Input: nums = [2,3,-2,4]
Output: 6
```

**Solution O(n)**
```python
def max_product(nums):
    cur_max = cur_min = best = nums[0]
    for i in range(1, len(nums)):
        if nums[i] < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(nums[i], cur_max * nums[i])
        cur_min = min(nums[i], cur_min * nums[i])
        best = max(best, cur_max)
    return best
```

---

### Problem 19: Median of Two Sorted Arrays (Hard)
```
Find median of two sorted arrays in O(log(min(m,n))).

Input: nums1 = [1,3], nums2 = [2]
Output: 2.0
```

**Solution O(log(min(m,n))) — binary search**
```python
def find_median_sorted_arrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        nums1_left  = nums1[i - 1] if i > 0 else float('-inf')
        nums1_right = nums1[i]     if i < m else float('inf')
        nums2_left  = nums2[j - 1] if j > 0 else float('-inf')
        nums2_right = nums2[j]     if j < n else float('inf')
        if nums1_left <= nums2_right and nums2_left <= nums1_right:
            if (m + n) % 2 == 1:
                return max(nums1_left, nums2_left)
            return (max(nums1_left, nums2_left) + min(nums1_right, nums2_right)) / 2.0
        elif nums1_left > nums2_right:
            hi = i - 1
        else:
            lo = i + 1
```

---

### Problem 20: Sliding Window Maximum (Hard)
```
Find maximum in each sliding window of size k.

Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
```

**Solution O(n) — monotonic deque**
```python
from collections import deque

def max_sliding_window(nums, k):
    result = []
    dq = deque()
    for i in range(len(nums)):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

---

## Pattern Quick Reference

```
Pattern           When to Use                         Complexity
────────────────────────────────────────────────────────────────
Hash Map          Two sum, complements, grouping      O(n)
Two Pointers      Sorted array, palindrome, container O(n log n) + O(n)
Sliding Window    Contiguous subarray/substring        O(n)
Prefix Sum        Range sum queries, subarray sum k   O(n) + O(1)
Kadane's          Max subarray/product                 O(n)
Monotonic Deque   Sliding window max/min               O(n)
Cyclic Sort       Missing/extra number, permutation    O(n)
Binary Search     Sorted arrays, search space          O(log n)
Matrix in-place   Zeroes, rotate, spiral               O(m×n)
```

---

## Common Mistakes to Avoid

```python
# ❌ Mistake 1: Using brute-force O(n²) when O(n) pattern exists
# 3Sum → sort + two-pointer, not nested triple loops

# ❌ Mistake 2: Forgetting to skip duplicates in 3Sum
while lo < hi and nums[lo] == nums[lo + 1]:
    lo += 1  # skip duplicates

# ❌ Mistake 3: Off-by-one in spiral / matrix problems
# Track boundaries carefully; use while loops with boundary checks

# ❌ Mistake 4: Modifying array while iterating without caution
# Cyclic sort: place element correctly BEFORE moving to next index

# ❌ Mistake 5: Product except self: using division instead of prefix/suffix
# Division fails with zeros and is disallowed in interviews
```

---

## Interview Questions

### Q1: How to find two sum in O(n)?
**Answer:** Hash map to store seen numbers and their indices.

### Q2: How to trap rain water?
**Answer:** Two pointers tracking left_max and right_max; add trapped water as min(left_max, right_max) - height[i].

### Q3: How to find missing positive in O(n)?
**Answer:** Cyclic sort — place each number at its correct position, then scan.

### Q4: Sliding window maximum approach?
**Answer:** Monotonic deque maintaining indices of decreasing values; front is always current max.

### Q5: How to merge intervals?
**Answer:** Sort by start time, then merge overlapping intervals in one pass.

### Q6: How to rotate a matrix in-place?
**Answer:** Transpose (swap matrix[i][j] with matrix[j][i]), then reverse each row.

### Q7: Why not use division for product-except-self?
**Answer:** Fails on zeros and is explicitly disallowed in interviews. Use prefix/suffix products.

### Q8: How to solve set-matrix-zeroes in O(1) space?
**Answer:** Use first row/column as markers; process inner matrix last; handle first row/col separately.

### Q9: What is the trick in next-permutation?
**Answer:** Find the rightmost element smaller than its successor, swap with smallest element to the right, then reverse the suffix.

### Q10: How to find median of two sorted arrays in O(log n)?
**Answer:** Binary search the partition of the smaller array; adjust partition until left half max <= right half min.

---

## 30+ Additional Practice Problems

```
Easy:
1.  Best time to buy stock II (LC 122)
2.  Single number (LC 136)
3.  Majority element (LC 169)
4.  Missing number (LC 268)
5.  Sort colors (Dutch flag, LC 75)

Medium:
6.  Subarray sum equals k (LC 560)
7.  Subarray sums divisible by k (LC 974)
8.  Increasing triplet subsequence (LC 334)
9.  Game of life in-place (LC 289)
10. Kadane's variant: max sum circular (LC 918)
11. Range sum query 2D immutable (LC 304)

Hard:
12. First missing positive (LC 41)
13. Candy (greedy, LC 135)
14. Minimum window substring (LC 76)
15. Range sum query - mutable (Fenwick/segment tree, LC 307)
```

---

## Summary

```
Patterns Covered:  Two pointers, prefix/suffix, sliding window,
                   cyclic sort, monotonic deque, matrix in-place

20 problems solved — covering all array interview archetypes.

Next Step:
Practice 5 more mixed problems from memory (no hints) and
do a 45-min timed mock before moving to Week 2 (Linked Lists).
```
