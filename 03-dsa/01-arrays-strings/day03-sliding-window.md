# Day 3 — Sliding Window

---

## Learning Objectives
- Master Sliding Window technique
- Learn fixed and variable window
- Practice with 5 problems

---

## Part 1: Sliding Window Concept (1 hour)

### What is Sliding Window?
```
Window of fixed size moves across array

[1, 2, 3, 4, 5, 6, 7]
 ^-----^              Window size = 3
    ^-----^
       ^-----^
```

### When to Use?
```
- Subarray/substring problems
- Fixed size window
- Variable size window
- Maximum/minimum in window
```

### Fixed Window Template
```python
def fixed_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### Variable Window Template
```python
def variable_window(arr, target):
    left = 0
    max_length = 0
    window_sum = 0
    
    for right in range(len(arr)):
        window_sum += arr[right]
        
        while window_sum > target:
            window_sum -= arr[left]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Maximum Sum Subarray of Size K
```
Find maximum sum of subarray of size k.

Input: arr = [1, 4, 2, 10, 23, 3, 1, 0, 20], k = 4
Output: 39 (10 + 23 + 3 + 1)
```

**Solution O(n)**
```python
def max_sum_subarray(arr, k):
    if len(arr) < k:
        return -1
    
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

# Test
print(max_sum_subarray([1, 4, 2, 10, 23, 3, 1, 0, 20], 4))  # 39
```

### Problem 2: Longest Substring Without Repeating Characters
```
Find length of longest substring without repeating characters.

Input: s = "abcabcbb"
Output: 3 ("abc")
```

**Solution O(n)**
```python
def longest_unique_substring(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length

# Test
print(longest_unique_substring("abcabcbb"))  # 3
print(longest_unique_substring("bbbbb"))     # 1
```

### Problem 3: Minimum Window Substring
```
Find minimum window in s that contains all characters of t.

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

**Solution O(n)**
```python
from collections import Counter

def min_window(s, t):
    if not s or not t:
        return ""
    
    t_count = Counter(t)
    required = len(t_count)
    
    left = 0
    formed = 0
    window_counts = {}
    
    min_length = float('inf')
    min_left = 0
    
    for right in range(len(s)):
        char = s[right]
        window_counts[char] = window_counts.get(char, 0) + 1
        
        if char in t_count and window_counts[char] == t_count[char]:
            formed += 1
        
        while formed == required:
            if right - left + 1 < min_length:
                min_length = right - left + 1
                min_left = left
            
            left_char = s[left]
            window_counts[left_char] -= 1
            if left_char in t_count and window_counts[left_char] < t_count[left_char]:
                formed -= 1
            
            left += 1
    
    return "" if min_length == float('inf') else s[min_left:min_left + min_length]

# Test
print(min_window("ADOBECODEBANC", "ABC"))  # "BANC"
```

### Problem 4: Sliding Window Maximum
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

# Test
print(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))  # [3, 3, 5, 5, 6, 7]
```

### Problem 5: Longest Substring with At Most K Distinct Characters
```
Find length of longest substring with at most k distinct characters.

Input: s = "eceba", k = 2
Output: 3 ("ece")
```

**Solution O(n)**
```python
def longest_substring_k_distinct(s, k):
    char_count = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length

# Test
print(longest_substring_k_distinct("eceba", 2))  # 3
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: When to use sliding window?
**Answer:** Subarray/substring problems with contiguous elements.

### Q2: Fixed vs variable window?
**Answer:** Fixed when window size is given, variable when we need to find optimal window.

### Q3: Time complexity?
**Answer:** O(n) - Each element is processed at most twice.

### Q4: How to handle dynamic window size?
**Answer:** Expand window until condition met, then shrink from left.

### Q5: What data structure to use?
**Answer:** Hash map for character counting, deque for max/min in window.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Maximum Sum Subarray (Medium) ✅
2. Longest Substring Without Repeating (Medium) ✅
3. Minimum Window Substring (Hard) ✅
4. Sliding Window Maximum (Hard) ✅
5. Longest Substring with K Distinct (Medium) ✅
```

### Tomorrow's Preview
```
Day 4: Prefix Sum + Kadane's
- Prefix sum array
- Range sum query
- Kadane's algorithm variations
- Maximum product subarray
```

---

## Summary

```
Today's Topics:
- Sliding window technique
- Fixed and variable window
- 5 problems solved

Key Takeaways:
- Use sliding window for contiguous subarray/substring
- Expand/shrink window based on condition
- O(n) time complexity
```
