## Chapter 1: Arrays, Strings, Two Pointers, Sliding Window, Prefix Sum

### 1.1 Theory

Arrays and strings are ~40% of all interview problems because nearly every technique (two pointers, sliding window, prefix sum, sorting-based greedy) is most naturally taught on them. Master this chapter and you've built the muscle for everything else.

**Two Pointers** — use when the array is sorted, or you're scanning from both ends, or partitioning in place.
**Sliding Window** — use for "longest/shortest subarray/substring satisfying condition X."
**Prefix Sum** — use for repeated range-sum queries, or "subarray sum equals K" style problems.

**Company signal:** Every company tests this chapter — it's foundational. Amazon and Google especially favor sliding window + hashmap combination problems.

### 1.2 Templates

```python
# Two Pointers (sorted array)
def two_pointer_template(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        curr = arr[left] + arr[right]
        if curr == target:
            return [left, right]
        elif curr < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]

# Sliding Window (variable size)
def sliding_window_template(s, condition_fn):
    left = 0
    best = 0
    window_state = {}
    for right in range(len(s)):
        # expand: add s[right] to window_state
        while not condition_fn(window_state):  # shrink while invalid
            # remove s[left] from window_state
            left += 1
        best = max(best, right - left + 1)
    return best

# Prefix Sum
def build_prefix_sum(arr):
    prefix = [0] * (len(arr) + 1)
    for i, n in enumerate(arr):
        prefix[i+1] = prefix[i] + n
    return prefix  # range_sum(i,j) = prefix[j+1] - prefix[i]
```

### 1.3 Full Solutions

**Problem 1: Two Sum**
```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []
```
Time O(n), Space O(n). **Pattern:** hashmap complement lookup.

---

**Problem 2: Best Time to Buy and Sell Stock**
```python
def max_profit(prices):
    min_price, profit = float('inf'), 0
    for p in prices:
        min_price = min(min_price, p)
        profit = max(profit, p - min_price)
    return profit
```
Time O(n), Space O(1). **Pattern:** single-pass running minimum.

---

**Problem 3: 3Sum**
```python
def three_sum(nums):
    nums.sort()
    res = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s == 0:
                res.append([nums[i], nums[l], nums[r]])
                l += 1; r -= 1
                while l < r and nums[l] == nums[l-1]: l += 1
                while l < r and nums[r] == nums[r+1]: r -= 1
            elif s < 0: l += 1
            else: r -= 1
    return res
```
Time O(n²), Space O(1) excl. output. **Pattern:** sort + fix one + two pointers.

---

**Problem 4: Container With Most Water**
```python
def max_area(height):
    l, r, best = 0, len(height) - 1, 0
    while l < r:
        best = max(best, min(height[l], height[r]) * (r - l))
        if height[l] < height[r]: l += 1
        else: r -= 1
    return best
```
Time O(n), Space O(1). **Pattern:** two pointers, always move the shorter wall.

---

**Problem 5: Trapping Rain Water**
```python
def trap(height):
    if not height: return 0
    l, r = 0, len(height) - 1
    left_max, right_max = height[l], height[r]
    water = 0
    while l < r:
        if left_max < right_max:
            l += 1
            left_max = max(left_max, height[l])
            water += left_max - height[l]
        else:
            r -= 1
            right_max = max(right_max, height[r])
            water += right_max - height[r]
    return water
```
Time O(n), Space O(1). **Pattern:** water at any index = min(max-left, max-right) - height[i]; two pointers avoid precomputing both arrays.

---

**Problem 6: Longest Substring Without Repeating Characters**
```python
def length_of_longest_substring(s):
    seen = {}
    left = max_len = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len
```
Time O(n), Space O(min(n, alphabet)). **Pattern:** sliding window with last-seen-index map.

---

**Problem 7: Minimum Window Substring**
```python
from collections import Counter

def min_window(s, t):
    if not s or not t: return ""
    need = Counter(t)
    missing = len(t)
    left = start = end = 0
    for right, ch in enumerate(s, 1):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        if missing == 0:
            while left < right and need[s[left]] < 0:
                need[s[left]] += 1
                left += 1
            if end == 0 or right - left < end - start:
                start, end = left, right
            need[s[left]] += 1
            missing += 1
            left += 1
    return s[start:end]
```
Time O(n), Space O(alphabet). **Pattern:** sliding window with a "missing count" instead of full comparison — the hardest-common sliding window problem, know it cold.

---

**Problem 8: Longest Repeating Character Replacement**
```python
from collections import defaultdict

def character_replacement(s, k):
    count = defaultdict(int)
    left = max_count = result = 0
    for right, ch in enumerate(s):
        count[ch] += 1
        max_count = max(max_count, count[ch])
        while (right - left + 1) - max_count > k:
            count[s[left]] -= 1
            left += 1
        result = max(result, right - left + 1)
    return result
```
Time O(n), Space O(1) (26 letters). **Pattern:** window valid if (window size - most frequent char count) ≤ k.

---

**Problem 9: Subarray Sum Equals K**
```python
from collections import defaultdict

def subarray_sum(nums, k):
    count = defaultdict(int)
    count[0] = 1
    total = result = 0
    for n in nums:
        total += n
        result += count[total - k]
        count[total] += 1
    return result
```
Time O(n), Space O(n). **Pattern:** prefix sum + hashmap frequency.

---

**Problem 10: Product of Array Except Self**
```python
def product_except_self(nums):
    n = len(nums)
    res = [1] * n
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n-1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]
    return res
```
Time O(n), Space O(1) excl. output. **Pattern:** prefix × suffix products, two passes.

---

**Problem 11: Maximum Subarray (Kadane's)**
```python
def max_subarray(nums):
    max_sum = curr = nums[0]
    for n in nums[1:]:
        curr = max(n, curr + n)
        max_sum = max(max_sum, curr)
    return max_sum
```
Time O(n), Space O(1). **Pattern:** at each index, extend or restart — Kadane's algorithm.

---

**Problem 12: Merge Intervals**
```python
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    res = [intervals[0]]
    for s, e in intervals[1:]:
        if s <= res[-1][1]:
            res[-1][1] = max(res[-1][1], e)
        else:
            res.append([s, e])
    return res
```
Time O(n log n), Space O(n). **Pattern:** sort by start, merge overlapping.

---

**Problem 13: Group Anagrams**
```python
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        groups["".join(sorted(s))].append(s)
    return list(groups.values())
```
Time O(n·k log k), Space O(n·k). **Pattern:** canonical-form hashmap key.

---

**Problem 14: Longest Palindromic Substring**
```python
def longest_palindrome(s):
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l+1:r]
    result = ""
    for i in range(len(s)):
        result = max(result, expand(i, i), expand(i, i+1), key=len)
    return result
```
Time O(n²), Space O(1). **Pattern:** expand around every possible center.

---

**Problem 15: Valid Palindrome (two pointer, alphanumeric only)**
```python
def is_palindrome(s):
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]
```
Time O(n), Space O(n). **Pattern:** basic two pointers / string filtering.

### 1.4 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

16. Sort Colors (Dutch flag, 3-way partition) — two pointers with a mid pointer
17. Remove Duplicates from Sorted Array — two pointers, write index
18. Move Zeroes — two pointers, write index
19. Four Sum — sort + fix two + two pointers
20. Boats to Save People — sort + two pointers greedy
21. Minimum Size Subarray Sum — sliding window, shrink while sum ≥ target
22. Find All Anagrams in a String — fixed-size sliding window + frequency map
23. Permutation in String — fixed-size sliding window + frequency map
24. Fruit Into Baskets — sliding window, at most 2 distinct types
25. Longest Substring with At Most K Distinct Characters — sliding window + hashmap size check
26. Range Sum Query - Immutable — prefix sum array
27. Continuous Subarray Sum (multiple of k) — prefix sum % k + hashmap
28. Maximum Product Subarray — track running max AND min (negative flips)
29. Next Permutation — find pivot from right, swap, reverse suffix
30. Spiral Matrix — four-boundary shrinking traversal
31. Rotate Image — transpose + reverse rows
32. Set Matrix Zeroes — use first row/col as marker for O(1) space
33. Gas Station — greedy, track total + running tank
34. Jump Game — greedy, track max reachable index
35. First Missing Positive — index-as-hashmap in-place trick

---
