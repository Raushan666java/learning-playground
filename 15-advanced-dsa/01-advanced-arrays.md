# Advanced Arrays (20 Problems)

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
6. 3Sum (15)
7. Container With Most Water (11)
8. Product of Array Except Self (238)
9. Maximum Subarray (53)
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

### Problem 11: Trapping Rain Water (Hard)
```
Calculate water trapped between bars.

Input: height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
Output: 6
```

**Solution O(n)**
```python
def trap(height):
    if not height:
        return 0
    
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    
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

### Problem 15: First Missing Positive (Hard)
```
Find smallest missing positive integer.

Input: nums = [3, 4, -1, 1]
Output: 2
```

**Solution O(n)**
```python
def first_missing_positive(nums):
    n = len(nums)
    
    # Place each number in its correct position
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
    
    # Find first missing
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    
    return n + 1
```

### Problem 20: Sliding Window Maximum (Hard)
```
Find maximum in each sliding window of size k.

Input: nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3
Output: [3, 3, 5, 5, 6, 7]
```

**Solution O(n)**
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

## Interview Questions

### Q1: How to find two sum in O(n)?
**Answer:** Use hash map to store seen numbers and their indices.

### Q2: How to trap rain water?
**Answer:** Use two pointers, track left_max and right_max.

### Q3: How to find missing positive in O(n)?
**Answer:** Use cyclic sort to place numbers in correct positions.

### Q4: Sliding window maximum optimal approach?
**Answer:** Use monotonic deque to maintain maximum in current window.

### Q5: How to merge intervals?
**Answer:** Sort by start time, then merge overlapping intervals.

---

## Summary

```
Pattern            Problems
──────────────────────────────
Two Pointers       10 problems
Prefix Sum         5 problems
Sliding Window     5 problems
Monotonic Stack    5 problems
Cyclic Sort        5 problems
```
