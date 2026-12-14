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

### Problem 6: Minimum Size Subarray Sum
```
Find minimal length of contiguous subarray with sum >= target.

Input: target = 7, nums = [2, 3, 1, 2, 4, 3]
Output: 2 ([4, 3])
```

**Solution O(n)**
```python
def min_subarray_sum(target, nums):
    left = 0
    window_sum = 0
    min_length = float('inf')
    
    for right in range(len(nums)):
        window_sum += nums[right]
        
        while window_sum >= target:
            min_length = min(min_length, right - left + 1)
            window_sum -= nums[left]
            left += 1
    
    return min_length if min_length != float('inf') else 0

print(min_subarray_sum(7, [2, 3, 1, 2, 4, 3]))  # 2
```

### Problem 7: Fruit Into Baskets
```
Collect maximum fruit where you can pick from at most 2 tree types.
(= longest subarray with at most 2 distinct values)

Input: fruits = [1, 2, 3, 2, 2]
Output: 4 ([2, 3, 2, 2])
```

**Solution O(n)**
```python
def total_fruit(fruits):
    basket = {}
    left = 0
    max_fruit = 0
    
    for right in range(len(fruits)):
        basket[fruits[right]] = basket.get(fruits[right], 0) + 1
        
        while len(basket) > 2:
            basket[fruits[left]] -= 1
            if basket[fruits[left]] == 0:
                del basket[fruits[left]]
            left += 1
        
        max_fruit = max(max_fruit, right - left + 1)
    
    return max_fruit

print(total_fruit([1, 2, 3, 2, 2]))  # 4
```

### Problem 8: Count Number of Nice Subarrays
```
Count subarrays with exactly k odd numbers.

Input: nums = [1, 1, 2, 1, 1], k = 3
Output: 2
```

**Solution O(n)**
```python
def number_of_subarrays(nums, k):
    # exactly k = at_most(k) - at_most(k-1)
    def at_most(k):
        left = 0
        count = 0
        result = 0
        for right in range(len(nums)):
            if nums[right] % 2 == 1:
                count += 1
            while count > k:
                if nums[left] % 2 == 1:
                    count -= 1
                left += 1
            result += right - left + 1
        return result
    
    return at_most(k) - at_most(k - 1)

print(number_of_subarrays([1, 1, 2, 1, 1], 3))  # 2
```

### Problem 9: Permutation in String
```
Check if s2 contains a permutation of s1.

Input: s1 = "ab", s2 = "eidbaooo"
Output: True (s2 contains "ba")
```

**Solution O(n)**
```python
from collections import Counter

def check_inclusion(s1, s2):
    if len(s1) > len(s2):
        return False
    
    s1_count = Counter(s1)
    window = Counter(s2[:len(s1)])
    
    if window == s1_count:
        return True
    
    for i in range(len(s1), len(s2)):
        window[s2[i]] += 1
        window[s2[i - len(s1)]] -= 1
        if window[s2[i - len(s1)]] == 0:
            del window[s2[i - len(s1)]]
        if window == s1_count:
            return True
    
    return False

print(check_inclusion("ab", "eidbaooo"))  # True
```

### Problem 10: Max Consecutive Ones III
```
Max number of consecutive 1s in array if you can flip at most k zeros.

Input: nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], k = 2
Output: 6
```

**Solution O(n)**
```python
def longest_ones(nums, k):
    left = 0
    zero_count = 0
    max_len = 0
    
    for right in range(len(nums)):
        if nums[right] == 0:
            zero_count += 1
        
        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len

print(longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2))  # 6
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Forgetting to shrink window for variable-size window
def wrong_max_sum(arr, target):
    left = 0
    s = 0
    result = 0
    for right in range(len(arr)):
        s += arr[right]
        if s > target:  # Should be while, not if
            s -= arr[left]
            left += 1
    # Multiple shrinks needed when single element exceeds target
    
# ✅ Always use while for shrink
def correct(arr, target):
    left = 0
    s = 0
    result = 0
    for right in range(len(arr)):
        s += arr[right]
        while s > target:
            s -= arr[left]
            left += 1
        result = max(result, right - left + 1)
    return result

# ❌ Mistake 2: Off-by-one in fixed window indexing
# window = arr[i-k:i] then slide
# Correct: window_sum = window_sum - arr[i-k] + arr[i] (i from k)

# ❌ Mistake 3: Using O(k) sum() each iteration
# O(n*k) too slow. Reuse previous window sum.

# ❌ Mistake 4: Deleting from dict while iterating
# Remove key only if count reaches 0, else increment left.

# ❌ Mistake 5: Applying sliding window to non-contiguous problems
# Sliding window only works for contiguous subarray/substring.
```

---

## Part 4: When to Use (and NOT Use) Sliding Window

```
✅ USE when:
- Subarray/substring is contiguous
- Window has a fixed size OR we expand/shrink
- Looking for max/min/valid window
- All elements same sign or characters

❌ DON'T use when:
- Subsequence (non-contiguous) — use two-pointer/DP
- Negative numbers with sum target — window breaks
- Need sorted/global properties — sorting/heap better
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: When to use sliding window?
**Answer:** Subarray/substring problems with contiguous elements where we maintain a window and use a hash map/pointer to track state.

### Q2: Fixed vs variable window?
**Answer:** Fixed when window size is given, variable when we need to find optimal window by expanding right and shrinking left.

### Q3: Time complexity?
**Answer:** O(n) - Each element is processed at most twice (once when right expands, once when left shrinks).

### Q4: How to handle dynamic window size?
**Answer:** Expand window until condition met, then shrink from left while condition violated.

### Q5: What data structure to use?
**Answer:** Hash map for character counting, deque for max/min in window, Counter for permutation checks.

### Q6: When does sliding window fail?
**Answer:** With negative numbers (window can't be shrunk monotonically), and for non-contiguous subsequences.

### Q7: What's the difference between two-pointer and sliding window?
**Answer:** Sliding window maintains a range between left and right with state; two-pointer often works outward/inward. Conceptually overlapping but sliding window implies tracking window state.

### Q8: How do you solve "exactly k" problems?
**Answer:** Use `at_most(k) - at_most(k-1)` trick to convert "exactly" to "at most".

### Q9: Explain the "Permutation in String" approach
**Answer:** Fixed window equal to s1 length; compare Counter of window to Counter(s1), sliding the window.

### Q10: What if you need to track max in a shrinking window?
**Answer:** Use a monotonic deque that maintains decreasing order; leftmost is always max.

---

## Part 6: 20+ Practice Problems

```
Easy:
1. Maximum average subarray I (LC 643)
2. Longest continuous increasing subsequence (LC 674)
3. Defuse the bomb (LC 1652)
4. Fixed-size sliding window max
5. Substrings of size three with distinct chars (LC 1876)

Medium:
6. Longest substring without repeating (LC 3)
7. Longest subarray of 1s after deleting one element (LC 1493)
8. Max consecutive ones III (LC 1004)
9. Longest substring with k distinct (LC 340)
10. Minimum size subarray sum (LC 209)
11. Fruit into baskets (LC 904)
12. Number of substrings containing all three chars (LC 1358)
13. Permutation in string (LC 567)
14. Find all anagrams in a string (LC 438)
15. Count number of nice subarrays (LC 1248)
16. Maximum points you can obtain from cards (LC 1423)

Hard:
17. Minimum window substring (LC 76)
18. Sliding window maximum (LC 239)
19. Substring with concatenation of all words (LC 30)
20. Minimum number of K consecutive bit flips (LC 995)
```

---

## Part 7: Template Cheat Sheet

```python
# FIXED WINDOW
def fixed(arr, k):
    window = sum(arr[:k])
    result = window
    for i in range(k, len(arr)):
        window += arr[i] - arr[i-k]   # add right, remove left
        result = max(result, window)
    return result

# VARIABLE WINDOW (maximize)
def variable_max(arr, condition):
    left = 0
    best = 0
    state = {}
    for right in range(len(arr)):
        # add arr[right] to state
        while not condition(state):   # invalid
            # remove arr[left] from state
            left += 1
        best = max(best, right - left + 1)
    return best

# VARIABLE WINDOW (minimize)
def variable_min(arr, condition):
    left = 0
    best = float('inf')
    state = {}
    for right in range(len(arr)):
        # add arr[right]
        while condition(state):       # valid, try to shrink
            best = min(best, right - left + 1)
            # remove arr[left]
            left += 1
    return best

# MONOTONIC DEQUE (max in window)
from collections import deque
def window_max(arr, k):
    dq = deque()
    result = []
    for i in range(len(arr)):
        while dq and dq[0] < i - k + 1:  # out of window
            dq.popleft()
        while dq and arr[dq[-1]] <= arr[i]:  # keep decreasing
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(arr[dq[0]])
    return result

# "EXACTLY K" TRICK
def exactly_k(arr, k):
    def at_most(k):
        ...
    return at_most(k) - at_most(k - 1)
```

---

## Part 8: Daily Practice (30 minutes)

### Today's Problems
```
1. Maximum Sum Subarray (Medium) ✅
2. Longest Substring Without Repeating (Medium) ✅
3. Minimum Window Substring (Hard) ✅
4. Sliding Window Maximum (Hard) ✅
5. Longest Substring with K Distinct (Medium) ✅
6. Minimum Size Subarray Sum (Medium) ✅
7. Fruit Into Baskets (Medium) ✅
8. Count Number of Nice Subarrays (Medium) ✅
9. Permutation in String (Medium) ✅
10. Max Consecutive Ones III (Medium) ✅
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
- 10 problems solved
- Common mistakes and templates

Key Takeaways:
- Use sliding window for contiguous subarray/substring
- Expand/shrink window based on condition
- O(n) time complexity
- Use at_most(k) trick for "exactly k"
- Use monotonic deque for window max/min
- Hash map tracks window state
```
