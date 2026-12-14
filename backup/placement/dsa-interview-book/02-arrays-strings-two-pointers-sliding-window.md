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

---

**Problem 16: Longest Substring with At Most K Distinct Characters**
```python
def length_of_longest_substring_k_distinct(s, k):
    count = defaultdict(int)
    left = result = 0
    for right, ch in enumerate(s):
        count[ch] += 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        result = max(result, right - left + 1)
    return result
```
Time O(n), Space O(k). **Pattern:** variable-size sliding window — window valid while distinct count ≤ k; shrink by removing left chars until valid again. This is the "fruit into baskets" / "longest substring k-distinct" family — the shrink condition (len(count) > k) is the whole trick.

---

**Problem 17: Find All Anagrams in a String**
```python
from collections import Counter

def find_anagrams(s, p):
    need = Counter(p)
    result = []
    left = 0
    matched = 0
    for right, ch in enumerate(s):
        if ch in need:
            need[ch] -= 1
            if need[ch] == 0:
                matched += 1
        if right >= len(p):  # window exceeds size of p, shrink left
            left_ch = s[left]
            if left_ch in need:
                if need[left_ch] == 0:
                    matched -= 1
                need[left_ch] += 1
            left += 1
        if matched == len(need):  # every char count matched exactly
            result.append(left)
    return result
```
Time O(n), Space O(alphabet). **Pattern:** fixed-size sliding window (size = len(p)) with a "matched chars" counter to avoid comparing full dicts each step. Compare against the naive O(n·k) version (comparing Counter each position) and understand why the matched-counter is O(n).

---

**Problem 18: Maximum Product Subarray**
```python
def max_product(nums):
    result = max_product = min_product = nums[0]
    for n in nums[1:]:
        if n < 0:
            max_product, min_product = min_product, max_product
        max_product = max(n, max_product * n)
        min_product = min(n, min_product * n)
        result = max(result, max_product)
    return result
```
Time O(n), Space O(1). **Pattern:** track BOTH the running max and running min product — because a negative number can flip a big negative min into a big positive max. This is the key difference from Kadane's for sums: multiplication cares about sign.

---

**Problem 19: First Missing Positive**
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
Time O(n), Space O(1). **Pattern:** use the array itself as a hashmap — place each number x in position x-1. The answer is the first position i where nums[i] != i+1. Constant extra space requirement rules out a set.

---

**Problem 20: Next Permutation**
```python
def next_permutation(nums):
    n = len(nums)
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    nums[i + 1:] = reversed(nums[i + 1:])
```
Time O(n), Space O(1). **Pattern:** scan from the right for the first descent (nums[i] < nums[i+1]), swap with the next greater value to its right, then reverse the suffix. If no descent found, the whole array is descending — reverse everything (next of the max is the min).

---

**Problem 21: Rotate Image (in-place 90°)**
```python
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
```
Time O(n²), Space O(1). **Pattern:** transpose (swap across the main diagonal) then reverse each row. Two obvious in-place operations compose into the rotation. Always start with this composition trick for matrix rotation/reflections.

---

**Problem 22: 3Sum Closest**
```python
def three_sum_closest(nums, target):
    nums.sort()
    closest = sum(nums[:3])
    for i in range(len(nums) - 2):
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if abs(s - target) < abs(closest - target):
                closest = s
            if s < target:
                l += 1
            elif s > target:
                r -= 1
            else:
                return s
    return closest
```
Time O(n²), Space O(1). **Pattern:** same sort + fix one + two pointers as 3Sum, but instead of collecting exact matches, track the closest sum seen so far. No deduplication needed here since we're tracking a value, not collecting tuples.

---

**Problem 23: Remove Duplicates from Sorted Array**
```python
def remove_duplicates(nums):
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```
Time O(n), Space O(1). **Pattern:** two-pointer "write index" technique — a slow pointer marks where to write, a fast pointer scans for the next unique element. This is the canonical in-place array compaction pattern used by Remove Duplicates and many partition problems.

---

**Problem 24: Move Zeroes**
```python
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
```
Time O(n), Space O(1). **Pattern:** same write-index two-pointer, but with a swap instead of overwrite — preserves the relative order of non-zero elements (which simple compaction would break if not done via swap).

---

**Problem 25: Minimum Size Subarray Sum**
```python
def min_subarray_len(target, nums):
    left = total = 0
    result = float('inf')
    for right, n in enumerate(nums):
        total += n
        while total >= target:
            result = min(result, right - left + 1)
            total -= nums[left]
            left += 1
    return result if result != float('inf') else 0
```
Time O(n), Space O(1). **Pattern:** variable-size sliding window — expand right, shrink left while the sum is ≥ target, tracking the minimum window length. All windows are "valid" once sum ≥ target, so we shrink as far as possible.

---

**Problem 26: Permutation in String**
```python
def check_inclusion(s1, s2):
    need = [0] * 26
    for ch in s1:
        need[ord(ch) - ord('a')] += 1
    left = 0
    for right, ch in enumerate(s2):
        need[ord(ch) - ord('a')] -= 1
        while left <= right and need[ord(s2[left]) - ord('a')] < 0:
            need[ord(s2[left]) - ord('a')] += 1
            left += 1
        if right - left + 1 == len(s1):
            return True
    return False
```
Time O(n), Space O(1). **Pattern:** sliding window where the window is valid if all remaining counts are >= 0; a window of exactly len(s1) with a valid count histogram means it's a permutation. Alternative: fixed window comparing two frequency arrays.

---

**Problem 27: Find All Duplicates in an Array (indices 1..n)**
```python
def find_duplicates(nums):
    result = []
    for n in nums:
        idx = abs(n) - 1
        if nums[idx] < 0:
            result.append(abs(n))
        else:
            nums[idx] = -nums[idx]
    return result
```
Time O(n), Space O(1). **Pattern:** sign-flipping trick — since values are in [1, n], use the array index as a hash key and negate the value at nums[val-1] to mark it as seen; a negative value means it was visited twice. This O(1)-space trick is asked a LOT at placements.

---

### 1.4 Edge Cases & Pitfalls

**Edge cases to always check for this chapter:**
- Empty array / empty string — many solutions break if you access index 0 without checking
- Single element — two-pointer loops `while left < right` become no-ops, return correct base case
- All elements equal — two-pointer/sliding window often gives the full length (or 1), verify it's right
- Negative numbers — especially for product subarray (sign flip), prefix sum (can go negative), sorted assumptions
- Duplicates — break two-pointer dedup logic (3Sum) and index-based hashing (First Missing Positive)
- Array with a single non-zero element (Move Zeroes) — write index never advances past it
- Integer overflow — product subarray can use bounded values in tests, but mention `MAX*MAX` risk in interviews
- Target not found / no valid window — return the specified sentinel (-1, 0, empty string)

**Common pitfalls:**
- **Two-pointer on unsorted array:** Two pointers ONLY work when the direction of movement is determined by a sorted property. On unsorted arrays, use a hashmap instead (e.g., don't two-pointer for Two Sum on unsorted input).
- **Sliding window shrinkage off-by-one:** When shrinking, remove the element at `left` FIRST, then increment — or you'll remove the wrong char.
- **Forgetting to `continue` on duplicate skip in 3Sum:** The inner skip loops must double-check bounds after l/r change, or you'll index out of range.
- **Mutable row reversal in Rotate Image:** Use `row.reverse()` on the reference to the actual list, not a copy.
- **Next Permutation edge:** If the array is fully descending, `i` becomes -1 — the reversal `nums[i+1:]` handles it as `nums[0:]`.
- **Product subarray sign flip:** If you don't swap max and min when `n < 0`, large positive products get lost when multiplied by a negative.

### 1.5 Mock Drill

Run through all of these quickly (aim for 5-10 min each) without looking at the solutions:

1. Two Sum — hashmap complement (O(n))
2. Container With Most Water — two pointers, move shorter
3. Longest Substring Without Repeating — sliding window + last-index map
4. Minimum Window Substring — sliding window + "missing count"
5. Subarray Sum Equals K — prefix hashmap
6. Maximum Product Subarray — track min AND max

**Mock interview questions to answer out loud:**
- For Minimum Window Substring: "Why can't we just use two pointers on a sorted version?" — because the ordering of characters matters, you need a frequency-map window.
- For First Missing Positive: "How do we achieve O(1) extra space?" — use the array as a hashmap via swap-to-position.
- For Rotate Image: "Can you do it without extra matrix?" — yes, transpose + reverse, both in place.

---

### 1.6 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

16. Longest Substring with At Most K Distinct Characters — sliding window, len(countmap) > k shrink (Full Solution 16 above)
17. Find All Anagrams in a String — fixed-size sliding window + matched counter (Full Solution 17 above)
18. Maximum Product Subarray — track running max AND min (negative flips) (Full Solution 18 above)
19. First Missing Positive — index-as-hashmap in-place trick (Full Solution 19 above)
20. Next Permutation — find pivot from right, swap, reverse suffix (Full Solution 20 above)
21. Rotate Image — transpose + reverse rows (Full Solution 21 above)
22. 3Sum Closest — sort + fix one + two pointers, track closest (Full Solution 22 above)
23. Remove Duplicates from Sorted Array — write-index two pointers (Full Solution 23 above)
24. Move Zeroes — write-index two pointers with swap (Full Solution 24 above)
25. Minimum Size Subarray Sum — sliding window, shrink while sum ≥ target (Full Solution 25 above)
26. Permutation in String — fixed-size sliding window + frequency map (Full Solution 26 above)
27. Find All Duplicates in an Array — sign-flipping in place (Full Solution 27 above)
28. Sort Colors (Dutch flag, 3-way partition) — three pointers: low, mid, high
29. Four Sum — sort + fix two + two pointers
30. Boats to Save People — sort + two pointers greedy
31. Fruit Into Baskets — same as "At Most 2 Distinct" sliding window
32. Range Sum Query - Immutable — prefix sum array
33. Continuous Subarray Sum (multiple of k) — prefix sum % k + hashmap
34. Spiral Matrix — four-boundary shrinking traversal
35. Set Matrix Zeroes — use first row/col as marker for O(1) space

---

### 1.7 Chapter Quiz

**1. When can you safely use the two-pointer technique on an array?**
(a) Any array
(b) Only sorted arrays, or when the problem has a monotonic property
(c) Only arrays with unique elements
(d) Only when the array is small

**2. In Maximum Product Subarray, why do we track the minimum running product?**
(a) To handle negative numbers, which can flip a large positive to negative and vice versa
(b) To return it as a fallback
(c) Because the problem asks for it
(d) To avoid integer overflow

**3. What is the key difference between Minimum Window Substring and Longest Substring Without Repeating Characters?**
(a) Minimum window shrinks only when all chars are present; longest shrinks when a repeat is found
(b) They're identical
(c) One is O(n), the other is O(n²)
(d) One uses two pointers, the other uses a queue

**4. The "write index" two-pointer technique is best used for what?**
(a) Sorting
(b) In-place array compaction / partitioning
(c) Finding subarrays
(d) Calculating prefix sums

**5. What makes First Missing Positive require O(1) space?**
(a) The interviewer asked to
(b) The problem explicitly forbids extra space, so we use the array as a hashmap
(c) It's impossible otherwise
(d) There's no such requirement

**Answers: 1-b, 2-a, 3-a, 4-b, 5-b**

---

### 1.8 Exercises

1. Implement Two Sum without a hashmap (O(n²) brute force), then the O(n) hashmap version. Compare their running times on an array of 100k elements.

2. Solve "A: Longest Substring Without Repeating" using the brute force O(n²) approach (check every substring), then the O(n) sliding window. Verify both pass basic tests.

3. For Minimum Window Substring, trace through `s = "ADOBECODEBANC", t = "ABC"` by hand, writing out the window and missing count at each step.

4. Rewrite Move Zeroes / Remove Duplicates to see the difference between overwrite and swap compaction.

5. Given two sorted arrays, use two pointers to merge them in O(n+m) time without using sort().

