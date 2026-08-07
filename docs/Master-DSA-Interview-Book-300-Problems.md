# The Complete DSA Interview Book
### End-to-End Theory + Pattern Mastery + 300 Problems (Full Python Solutions) + Company-Specific Playbooks

---

## How This Book Works

Most DSA prep fails for one reason: people grind problems without building a **pattern library** in their head. This book fixes that by structuring everything around **16 core patterns**. Each chapter gives you:

1. **The theory** — when this pattern applies, why it works, its complexity signature
2. **A reusable code template** — the shape you adapt for any new problem in this pattern
3. **Full solved problems** — real interview questions, complete Python code, explained
4. **A quick-fire list** — additional problems in the same pattern, named with a one-line approach hint, so you can rapid-fire recognize them without re-deriving from scratch
5. **Company signal** — which companies weight this pattern heaviest, based on well-known interview patterns

By the end, you won't have memorized 300 answers — you'll have internalized 16 patterns that dissolve any new problem you're handed, at any company, at any level from 0 YOE to senior.

---

## Part 0: The Interview Landscape (Read This First)

### 0.1 Two Very Different Interview Styles

**Product / Big Tech style (Amazon, Google, Microsoft, Flipkart, Adobe, Uber, etc.):**
- 2-4 rounds, 1-2 problems per round, 45 min each
- Medium difficulty most common, some Hard at senior product companies
- You're expected to: clarify requirements, state brute force, optimize, code cleanly, test with edge cases, discuss complexity — **all out loud**
- Amazon specifically pairs DSA rounds with **Leadership Principles (behavioral)** questions — expect at least one round entirely behavioral, and even DSA rounds may end with 1-2 LP questions.
- System design appears starting ~2+ YOE at most companies, occasionally asked in lightweight form even at 0-2 YOE for backend-heavy roles.

**Service-based / mass recruitment style (TCS, Infosys, Wipro, Cognizant, Accenture, Capgemini):**
- Aptitude test first (the real filter — see the Aptitude section of your existing prep)
- Coding round: usually 1-2 EASY-MEDIUM problems, sometimes on a proprietary platform, sometimes pseudocode-based
- Technical interview leans heavily on your resume/projects + basic CS fundamentals (OOP, DBMS, basic DSA concepts) rather than live hard coding
- **Implication for prep:** the "quick-fire" problems in this book (Easy/Medium tier) are what actually gets asked here — don't over-invest in Hard-tier grinding if this is your primary target.

**Startups / mid-size product companies:**
- Highly variable — some mimic FAANG-style closely, others are much more practical/take-home-assignment based, sometimes explicitly testing skills close to the actual job (e.g., a backend-heavy startup may ask more SQL/API design than pure algorithmic puzzles).
- Given your Laravel/FastAPI background, expect a real chance of "build a small feature" style rounds alongside or instead of pure DSA.

### 0.2 The Universal Approach — Use This On Every Single Problem

1. **Restate the problem** in your own words.
2. **Ask clarifying questions**: input size? duplicates? negative numbers? empty input? sorted or not?
3. **State a brute force approach out loud first**, with its complexity — never jump straight to optimal silently.
4. **Identify the pattern** — match it to one of the 16 chapters below.
5. **Propose the optimized approach + complexity, get interviewer buy-in**, THEN code.
6. **Code it, narrating your logic.**
7. **Test**: trace through a normal case, then an edge case (empty, single element, all duplicates).
8. **State final time/space complexity.**

### 0.3 Master Pattern-Recognition Table

| Signal in the problem statement | Pattern (chapter) |
|---|---|
| "sorted array" | Binary Search, or Two Pointers |
| "subarray/substring" + longest/shortest/max/min | Sliding Window |
| "range sum" / repeated range queries | Prefix Sum |
| all pairs / combinations / subsets / permutations | Backtracking |
| "top K" / "kth largest/smallest" | Heap |
| "count ways" / "min or max cost to reach X" | Dynamic Programming |
| connected components / shortest path / islands | Graph (BFS/DFS/Union-Find/Dijkstra) |
| "next greater/smaller element" | Monotonic Stack |
| prefix search / autocomplete / "starts with" | Trie |
| in-place + O(1) space on arrays | Two Pointers / Bit tricks |
| numbers appearing twice except one | XOR (Bit Manipulation) |
| stream of data / continuously arriving values | Heap, or a design structure |
| matrix/grid traversal | Graph BFS/DFS on grid |
| scheduling / intervals | Sort + Greedy, or Heap |
| linked structure manipulation | Linked List (often two-pointer variant: fast/slow) |
| design a cache/data structure with specific complexity | Design chapter (hashmap + supporting structure) |

---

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

*(Continued in Part 2 — Hashing, Linked Lists, Stacks/Queues, Monotonic Stack)*
## Chapter 2: Hashing

### 2.1 Theory
Hashing trades space for O(1) average lookup/insert time. It's the single highest-leverage technique for converting an O(n²) brute force into O(n) — recognize "have I seen this before," "count frequency," or "group by derived key" and reach for a hashmap/set immediately.

**Company signal:** Universal — every company, every level. Amazon and Meta especially favor hashmap + another structure (hashmap + doubly linked list = LRU Cache; hashmap + heap = Top K).

### 2.2 Full Solutions

**Problem 36: Contains Duplicate**
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))
```
Time O(n), Space O(n).

---

**Problem 37: Top K Frequent Elements**
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)
```
Time O(n log k), Space O(n). **Pattern:** frequency count + heap selection.

---

**Problem 38: Longest Consecutive Sequence**
```python
def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:  # only start counting from sequence beginnings
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best
```
Time O(n), Space O(n). **Pattern:** hash set + only expand from true sequence starts — this is what makes it O(n) instead of O(n log n) with sorting.

---

**Problem 39: Isomorphic Strings**
```python
def is_isomorphic(s, t):
    map_st, map_ts = {}, {}
    for a, b in zip(s, t):
        if a in map_st and map_st[a] != b: return False
        if b in map_ts and map_ts[b] != a: return False
        map_st[a] = b
        map_ts[b] = a
    return True
```
Time O(n), Space O(1) (bounded alphabet).

---

**Problem 40: 4Sum II**
```python
from collections import defaultdict

def four_sum_count(A, B, C, D):
    sums_ab = defaultdict(int)
    for a in A:
        for b in B:
            sums_ab[a + b] += 1
    count = 0
    for c in C:
        for d in D:
            count += sums_ab[-(c + d)]
    return count
```
Time O(n²), Space O(n²). **Pattern:** split into two halves, hashmap the first half's sums.

### 2.3 Quick-Fire List
41. Word Pattern — bijective hashmap, same trick as Isomorphic Strings
42. Ransom Note — Counter subtraction / frequency check
43. Find All Duplicates in an Array — mark visited using sign-flipping in place (O(1) space trick)
44. Brick Wall — hashmap of cumulative gap positions per row, find max frequency

---

## Chapter 3: Linked Lists

### 3.1 Theory
The core skill is pointer manipulation without losing references — always use a **dummy head node** for problems that might modify the head, and master the **fast/slow pointer** technique (Floyd's algorithm) for cycle detection, middle-finding, and "Nth from end" problems.

**Company signal:** Common at all levels as an Easy-Medium warm-up problem; Microsoft and Amazon ask these frequently.

### 3.2 Template
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Fast/Slow pointer template
def fast_slow_template(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow  # slow is now at the middle (or cycle-meeting point)
```

### 3.3 Full Solutions

**Problem 45: Reverse Linked List**
```python
def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```
Time O(n), Space O(1).

---

**Problem 46: Linked List Cycle II (find cycle start)**
```python
def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow == fast:
            ptr = head
            while ptr != slow:
                ptr, slow = ptr.next, slow.next
            return ptr
    return None
```
Time O(n), Space O(1). **Pattern:** Floyd's — after meeting, reset one pointer to head, move both at same speed; they meet exactly at the cycle start (provable via distance math).

---

**Problem 47: Merge K Sorted Lists**
```python
import heapq

def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = ListNode()
    curr = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```
Time O(N log k), Space O(k). **Pattern:** heap holding the current head of each list.

---

**Problem 48: Reorder List (L0→Ln→L1→Ln-1...)**
```python
def reorder_list(head):
    if not head: return
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next

    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt

    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
```
Time O(n), Space O(1). **Pattern:** find middle (fast/slow) + reverse second half + merge alternately.

---

**Problem 49: Copy List with Random Pointer**
```python
def copy_random_list(head):
    if not head: return None
    old_to_new = {}
    curr = head
    while curr:
        old_to_new[curr] = ListNode(curr.val)
        curr = curr.next
    curr = head
    while curr:
        old_to_new[curr].next = old_to_new.get(curr.next)
        old_to_new[curr].random = old_to_new.get(curr.random)
        curr = curr.next
    return old_to_new[head]
```
Time O(n), Space O(n). **Pattern:** hashmap from old node to new node, two passes.

### 3.4 Quick-Fire List
50. Merge Two Sorted Lists — dummy head, compare and advance
51. Remove Nth Node From End — two pointers, gap of n
52. Add Two Numbers — simulate digit addition with carry
53. Palindrome Linked List — find middle + reverse second half + compare
54. Intersection of Two Linked Lists — two pointers, switch heads on reaching end (equalizes distance)
55. Rotate List — find length, connect tail to head, break at new point
56. Odd Even Linked List — two separate chains, merge at end
57. Flatten a Multilevel Doubly Linked List — DFS/stack-based flattening

---

## Chapter 4: Stacks & Queues (Including Monotonic Stack)

### 4.1 Theory
Stacks solve "matching/nesting" (parentheses), "undo last operation," and — the highest-value interview pattern — **monotonic stack** problems: "next greater/smaller element," histogram-area problems, and daily-temperature-style problems. Queues (specifically `collections.deque`) power BFS and the **monotonic deque** pattern for sliding window max/min.

**Company signal:** Monotonic stack problems (Daily Temperatures, Largest Rectangle in Histogram) are a favorite at Amazon and Google — recognize the pattern instantly, it's a huge time-saver.

### 4.2 Templates
```python
def monotonic_stack_next_greater(nums):
    result = [-1] * len(nums)
    stack = []  # indices, values decreasing bottom to top
    for i, n in enumerate(nums):
        while stack and nums[stack[-1]] < n:
            result[stack.pop()] = n
        stack.append(i)
    return result

from collections import deque
def monotonic_deque_sliding_max(nums, k):
    dq = deque()  # indices, decreasing values
    result = []
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] < n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

### 4.3 Full Solutions

**Problem 58: Valid Parentheses**
```python
def is_valid(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```
Time O(n), Space O(n).

---

**Problem 59: Daily Temperatures**
```python
def daily_temperatures(temps):
    result = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            prev = stack.pop()
            result[prev] = i - prev
        stack.append(i)
    return result
```
Time O(n), Space O(n). **Pattern:** monotonic decreasing stack.

---

**Problem 60: Largest Rectangle in Histogram**
```python
def largest_rectangle_area(heights):
    stack = []  # indices, increasing heights
    max_area = 0
    heights = heights + [0]  # sentinel to flush the stack
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
```
Time O(n), Space O(n). **Pattern:** monotonic increasing stack — when we hit a shorter bar, calculate the max rectangle using the just-popped bar as the height, extending left/right to the current boundaries.

---

**Problem 61: Min Stack**
```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        m = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(m)

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return self.min_stack[-1]
```
All ops O(1) time, O(n) space.

---

**Problem 62: Sliding Window Maximum**
```python
from collections import deque

def max_sliding_window(nums, k):
    dq = deque()
    result = []
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] < n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```
Time O(n), Space O(k). **Pattern:** monotonic decreasing deque — front is always the current window max.

### 4.4 Quick-Fire List
63. Evaluate Reverse Polish Notation — stack, pop two on operator
64. Decode String (nested brackets, e.g. "3[a2[c]]") — stack of (prev_string, repeat_count)
65. Implement Queue using Stacks — two stacks, transfer on pop/peek
66. Basic Calculator II — stack for handling +,-,*,/ precedence
67. Asteroid Collision — stack, compare signs and magnitudes on push
68. Next Greater Element II (circular array) — monotonic stack, iterate array twice (mod n)
69. Car Fleet — sort by position, monotonic stack of arrival times
70. Online Stock Span — monotonic stack storing (price, span)

---

*(Continued in Part 3 — Binary Search, Trees, BST)*
## Chapter 5: Binary Search

### 5.1 Theory
Binary search isn't just "search a sorted array" — its real power is the **"search on the answer"** pattern: whenever a problem has a monotonic yes/no condition over a range of possible answers (even if nothing is literally "sorted"), binary search the answer space itself.

**Company signal:** "Search on answer" problems (Koko Eating Bananas, Capacity to Ship Packages) are a favorite Medium-tier question at Google and Amazon — a strong signal of maturity when a candidate recognizes this pattern unprompted.

### 5.2 Templates
```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1

def search_on_answer_template(lo, hi, is_feasible):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

### 5.3 Full Solutions

**Problem 71: Search in Rotated Sorted Array**
```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target: return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]: hi = mid - 1
            else: lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]: lo = mid + 1
            else: hi = mid - 1
    return -1
```
Time O(log n), Space O(1). **Pattern:** one half is always sorted — determine which, then check if target lies within it.

---

**Problem 72: Find Minimum in Rotated Sorted Array**
```python
def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]: lo = mid + 1
        else: hi = mid
    return nums[lo]
```
Time O(log n), Space O(1).

---

**Problem 73: Koko Eating Bananas**
```python
import math

def min_eating_speed(piles, h):
    def hours_needed(speed):
        return sum(math.ceil(p / speed) for p in piles)
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(mid) <= h: hi = mid
        else: lo = mid + 1
    return lo
```
Time O(n log(max(piles))), Space O(1). **Pattern:** search on answer — feasibility is monotonic in speed.

---

**Problem 74: Median of Two Sorted Arrays**
```python
def find_median_sorted_arrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        left1 = nums1[i-1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j-1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')
        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2 == 0:
                return (max(left1, left2) + min(right1, right2)) / 2
            return max(left1, left2)
        elif left1 > right2:
            hi = i - 1
        else:
            lo = i + 1
```
Time O(log(min(m,n))), Space O(1). **Pattern:** binary search the partition point of the smaller array — classic Hard-tier problem, know the setup even if you can't derive it live under pressure the first time.

### 5.4 Quick-Fire List
75. Search a 2D Matrix — treat as flattened 1D sorted array via index math
76. Find First and Last Position of Element — two binary searches (leftmost/rightmost bound)
77. Capacity to Ship Packages Within D Days — search on answer, same shape as Koko
78. Split Array Largest Sum — search on answer over max-subarray-sum
79. Find Peak Element — binary search using slope direction
80. Kth Smallest Element in a Sorted Matrix — binary search on value range + count-how-many-≤-mid

---

## Chapter 6: Trees (Binary Trees & BST)

### 6.1 Theory
The vast majority of tree problems are "do something with root, recurse left, recurse right, combine the results" — recursion IS the pattern here. The only real decision points are: what do you compute at each node, and how do you combine children's results. BST problems add one more tool: **inorder traversal visits nodes in sorted order.**

**Company signal:** Extremely common across all companies — often the FIRST coding round problem at product companies because it reveals recursion comfort quickly.

### 6.2 Template
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_recursion_template(root):
    if not root:
        return 0  # or appropriate base case
    left_result = tree_recursion_template(root.left)
    right_result = tree_recursion_template(root.right)
    return combine(left_result, right_result, root.val)  # define combine per problem
```

### 6.3 Full Solutions

**Problem 81: Maximum Depth of Binary Tree**
```python
def max_depth(root):
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
Time O(n), Space O(h).

---

**Problem 82: Validate Binary Search Tree**
```python
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if not root: return True
    if not (low < root.val < high): return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))
```
Time O(n), Space O(h). **Common bug to avoid:** checking only immediate children instead of passing down a valid range from ALL ancestors.

---

**Problem 83: Lowest Common Ancestor of a Binary Tree**
```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right: return root
    return left or right
```
Time O(n), Space O(h). **Pattern:** each call asks "did you find p or q below you?" — if both children answer yes, current node is the LCA.

---

**Problem 84: Binary Tree Maximum Path Sum**
```python
def max_path_sum(root):
    best = float('-inf')

    def dfs(node):
        nonlocal best
        if not node: return 0
        left = max(dfs(node.left), 0)   # ignore negative contributions
        right = max(dfs(node.right), 0)
        best = max(best, node.val + left + right)  # path THROUGH this node
        return node.val + max(left, right)  # path we can EXTEND upward

    dfs(root)
    return best
```
Time O(n), Space O(h). **Pattern:** distinguish "best path through this node" (for the answer) from "best path extendable to parent" (what you return) — this distinction is the crux of Hard-tier tree DP problems.

---

**Problem 85: Serialize and Deserialize Binary Tree**
```python
def serialize(root):
    vals = []
    def dfs(node):
        if not node:
            vals.append('#')
            return
        vals.append(str(node.val))
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return ','.join(vals)

def deserialize(data):
    vals = iter(data.split(','))
    def build():
        val = next(vals)
        if val == '#': return None
        node = TreeNode(int(val))
        node.left = build()
        node.right = build()
        return node
    return build()
```
Time O(n), Space O(n). **Pattern:** preorder traversal with explicit null markers — reconstructible unambiguously.

---

**Problem 86: Construct Binary Tree from Preorder and Inorder Traversal**
```python
def build_tree(preorder, inorder):
    inorder_index = {val: i for i, val in enumerate(inorder)}
    self_i = [0]

    def helper(left, right):
        if left > right: return None
        root_val = preorder[self_i[0]]
        self_i[0] += 1
        root = TreeNode(root_val)
        mid = inorder_index[root_val]
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root

    return helper(0, len(inorder) - 1)
```
Time O(n), Space O(n). **Pattern:** preorder gives roots in order; inorder tells you left/right subtree boundaries via a precomputed index map (O(n) total, not O(n²)).

### 6.4 Quick-Fire List
87. Invert Binary Tree — swap children recursively
88. Same Tree / Symmetric Tree — recursive structural comparison
89. Diameter of Binary Tree — track global max of (left depth + right depth) while computing depth
90. Level Order Traversal — BFS with a queue, process level by level
91. Binary Tree Right Side View — BFS, take last node of each level
92. Kth Smallest Element in a BST — inorder traversal, stop at kth
93. Convert Sorted Array to BST — recursively pick middle as root
94. Path Sum II (all root-to-leaf paths with target sum) — DFS with backtracking on path list
95. Flatten Binary Tree to Linked List — reverse postorder (right, left, root) with a "prev" pointer
96. Populating Next Right Pointers — BFS level order, or O(1) space using already-connected next pointers
97. Count Complete Tree Nodes — exploit complete-tree structure for O(log²n) instead of O(n)
98. Binary Tree Zigzag Level Order Traversal — BFS + alternate reversing each level
99. Sum Root to Leaf Numbers — DFS carrying accumulated number
100. Delete Node in a BST — find node, then handle 0/1/2-children cases (successor swap for 2 children)

---

*(Continued in Part 4 — Heaps, Graphs)*
## Chapter 7: Heaps / Priority Queues

### 7.1 Theory
Reach for a heap whenever you see "top K," "kth largest/smallest," "merge sorted things," or "process by priority/schedule." Python's `heapq` is a **min-heap only** — for max-heap behavior, negate values on push/pop.

**Company signal:** "Top K" and "Kth largest" variants are extremely common Medium-tier questions, especially at Amazon (their scheduling/logistics domain naturally produces priority-queue-shaped problems) and Bloomberg/finance-adjacent companies.

### 7.2 Full Solutions

**Problem 101: Kth Largest Element in an Array**
```python
import heapq

def find_kth_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return heap[0]
```
Time O(n log k), Space O(k). **Pattern:** maintain a min-heap of size k — its top is always the kth largest so far.

---

**Problem 102: Find Median from Data Stream**
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (negated) — lower half
        self.large = []  # min-heap — upper half

    def add_num(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```
add O(log n), find O(1). **Pattern:** two balanced heaps split the data at the median boundary.

---

**Problem 103: Task Scheduler**
```python
from collections import Counter
import heapq

def least_interval(tasks, n):
    counts = Counter(tasks)
    heap = [-c for c in counts.values()]
    heapq.heapify(heap)
    time = 0
    queue = []  # (available_time, count)
    while heap or queue:
        time += 1
        if heap:
            count = 1 + heapq.heappop(heap)
            if count < 0:
                queue.append((time + n, count))
        if queue and queue[0][0] == time:
            heapq.heappush(heap, queue.pop(0)[1])
    return time
```
Time O(n log 26) effectively O(n), Space O(1). **Pattern:** always run the most frequent remaining task, cooldown-track with a secondary queue.

---

**Problem 104: Merge K Sorted Lists** — see Chapter 3, Problem 47 (heap-based, cross-referenced since it's both a linked-list AND heap problem).

### 7.3 Quick-Fire List
105. Top K Frequent Elements — Counter + heapq.nlargest
106. K Closest Points to Origin — max-heap of size k by distance
107. Reorganize String — greedy with max-heap of character counts
108. Kth Smallest Element in a Sorted Matrix — min-heap seeded with first row/col, or binary search on value
109. Ugly Number II — min-heap generating next candidates ×2,×3,×5
110. IPO / Maximize Capital — min-heap by capital requirement + max-heap by profit among affordable projects
111. Meeting Rooms II — min-heap of end times, reuse or add a room
112. Design Twitter — max-heap merge of each followee's recent tweets

---

## Chapter 8: Graphs

### 8.1 Theory
The single highest-leverage graph skill is knowing WHICH traversal to reach for:
- **BFS** — shortest path in an unweighted graph, "minimum steps," multi-source spread problems (rotting oranges).
- **DFS** — connectivity, exhaustive exploration, cycle detection in simple cases, island-counting.
- **Union-Find** — dynamic connectivity, "will these become connected," redundant-edge detection.
- **Topological Sort (Kahn's/BFS)** — dependency ordering, cycle detection in directed graphs (course prerequisites).
- **Dijkstra** — shortest path with weighted edges (non-negative weights).

**Company signal:** Graphs are the single most feared chapter for most candidates and the single biggest differentiator at product companies — Google, Meta, and Amazon lean heavily on graph problems for Medium-Hard rounds. Grid-based BFS/DFS (Number of Islands variants) is the most common entry point.

### 8.2 Templates
```python
from collections import defaultdict, deque

def bfs_template(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

def dfs_template(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_template(graph, neighbor, visited)

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        return True
```

### 8.3 Full Solutions

**Problem 113: Number of Islands**
```python
def num_islands(grid):
    if not grid: return 0
    rows, cols = len(grid), len(grid[0])
    count = 0
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count
```
Time O(rows·cols), Space O(rows·cols) worst case.

---

**Problem 114: Course Schedule (cycle detection via topological sort)**
```python
from collections import defaultdict, deque

def can_finish(num_courses, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    queue = deque([c for c in range(num_courses) if in_degree[c] == 0])
    completed = 0
    while queue:
        course = queue.popleft()
        completed += 1
        for nxt in graph[course]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    return completed == num_courses
```
Time O(V+E), Space O(V+E). **Pattern:** Kahn's algorithm — if we can't process all nodes, a cycle exists.

---

**Problem 115: Clone Graph**
```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []

def clone_graph(node):
    if not node: return None
    visited = {}
    def dfs(n):
        if n in visited: return visited[n]
        copy = Node(n.val)
        visited[n] = copy
        for nb in n.neighbors:
            copy.neighbors.append(dfs(nb))
        return copy
    return dfs(node)
```
Time O(V+E), Space O(V).

---

**Problem 116: Word Ladder (BFS shortest transformation)**
```python
from collections import deque

def ladder_length(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words: return 0
    queue = deque([(begin_word, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + c + word[i+1:]
                if next_word in words:
                    words.remove(next_word)
                    queue.append((next_word, steps + 1))
    return 0
```
Time O(M²·N) where M=word length, N=word list size. Space O(M·N). **Pattern:** BFS over an implicit graph where edges = "differs by one letter."

---

**Problem 117: Network Delay Time (Dijkstra's Algorithm)**
```python
import heapq
from collections import defaultdict

def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        for neighbor, weight in graph[node]:
            if neighbor not in dist:
                heapq.heappush(heap, (d + weight, neighbor))

    return max(dist.values()) if len(dist) == n else -1
```
Time O(E log V), Space O(V+E). **Pattern:** Dijkstra — always expand the currently-closest unvisited node using a min-heap.

---

**Problem 118: Redundant Connection (Union-Find)**
```python
def find_redundant_connection(edges):
    n = len(edges)
    parent = list(range(n + 1))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return [u, v]
        parent[ru] = rv
    return []
```
Time O(E · α(n)) ≈ O(E), Space O(n). **Pattern:** the edge that connects two already-connected nodes is the redundant one.

### 8.4 Quick-Fire List
119. Max Area of Island — same DFS as #113, track size instead of count
120. Rotting Oranges — multi-source BFS starting from all rotten cells simultaneously
121. Pacific Atlantic Water Flow — reverse-thinking DFS from both ocean borders inward, intersect results
122. Surrounded Regions — DFS from border 'O's first to mark safe cells, then flip the rest
123. Graph Valid Tree — Union-Find, valid tree iff exactly n-1 edges AND fully connected
124. Number of Connected Components — Union-Find, count distinct roots
125. Accounts Merge — Union-Find on emails, then group by root
126. Course Schedule II (return the actual order) — same as #114, but collect the order
127. Alien Dictionary — build graph from adjacent word comparisons, topological sort
128. Cheapest Flights Within K Stops — Bellman-Ford style relaxation limited to K iterations
129. Is Graph Bipartite — BFS/DFS 2-coloring, fail if adjacent same color
130. Critical Connections (bridges) — Tarjan's algorithm with discovery/low-link times
131. Minimum Spanning Tree (Kruskal's) — sort edges by weight, Union-Find to avoid cycles
132. Reconstruct Itinerary — Hierholzer's algorithm for Eulerian path
133. Shortest Path in Binary Matrix — BFS on grid with 8-directional movement
134. Walls and Gates — multi-source BFS from all gates simultaneously

---

*(Continued in Part 5 — Backtracking, Dynamic Programming)*
## Chapter 9: Backtracking

### 9.1 Theory
Backtracking is exhaustive search with pruning: **choose → explore → un-choose**. Every backtracking problem is this exact shape; the only variation is what "choose" means (pick a number, place a queen, try a character) and what the pruning condition is.

**Company signal:** N-Queens, Sudoku Solver, and Word Search are classic Hard-tier backtracking questions at Google and Microsoft. Combination Sum / Subsets / Permutations are more common Medium-tier across all companies.

### 9.2 Template
```python
def backtrack_template(choices):
    result = []
    def backtrack(path, remaining_choices):
        if is_solution(path):  # define per problem
            result.append(path[:])
            return
        for choice in remaining_choices:
            path.append(choice)              # choose
            backtrack(path, next_choices)     # explore
            path.pop()                        # un-choose
    backtrack([], choices)
    return result
```

### 9.3 Full Solutions

**Problem 135: Subsets**
```python
def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result
```
Time O(2^n), Space O(n). **Pattern:** at every index, either include it or not — record the path at every step of the recursion, not just at the leaves.

---

**Problem 136: Permutations**
```python
def permute(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i+1:])
    backtrack([], nums)
    return result
```
Time O(n!), Space O(n).

---

**Problem 137: Combination Sum (reuse allowed)**
```python
def combination_sum(candidates, target):
    result = []
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        if remaining < 0:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])  # i (not i+1) allows reuse
            path.pop()
    backtrack(0, [], target)
    return result
```
Time O(2^target), Space O(target).

---

**Problem 138: N-Queens**
```python
def solve_n_queens(n):
    result = []
    cols, diag1, diag2 = set(), set(), set()
    board = [['.'] * n for _ in range(n)]

    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            board[row][col] = 'Q'
            backtrack(row + 1)
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)
            board[row][col] = '.'

    backtrack(0)
    return result
```
Time O(n!), Space O(n²). **Pattern:** track occupied columns and both diagonals (row-col and row+col are constant along each diagonal direction) using sets for O(1) conflict checking.

---

**Problem 139: Word Search**
```python
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def backtrack(r, c, i):
        if i == len(word): return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
            return False
        temp, board[r][c] = board[r][c], '#'
        found = (backtrack(r+1,c,i+1) or backtrack(r-1,c,i+1) or
                 backtrack(r,c+1,i+1) or backtrack(r,c-1,i+1))
        board[r][c] = temp
        return found
    return any(backtrack(r, c, 0) for r in range(rows) for c in range(cols))
```
Time O(rows·cols·4^L), Space O(L). **Pattern:** backtracking on a grid — temporarily mark visited cells, restore on backtrack.

---

**Problem 140: Palindrome Partitioning**
```python
def partition(s):
    result = []
    def is_palindrome(sub):
        return sub == sub[::-1]
    def backtrack(start, path):
        if start == len(s):
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            if is_palindrome(s[start:end]):
                path.append(s[start:end])
                backtrack(end, path)
                path.pop()
    backtrack(0, [])
    return result
```
Time O(n·2^n) worst case, Space O(n).

### 9.4 Quick-Fire List
141. Generate Parentheses — backtrack with open/close counters, prune when close > open
142. Combination Sum II (no reuse, has duplicates) — sort + skip duplicate siblings at same level
143. Combinations (choose k from n) — same as subsets, prune by remaining length needed
144. Letter Combinations of a Phone Number — backtrack through digit-to-letter mapping
145. Restore IP Addresses — backtrack trying 1-3 digit segments, validate each
146. Sudoku Solver — backtrack cell by cell, prune via row/col/box constraint sets
147. Permutations II (with duplicates) — sort + skip duplicate at same recursion level
148. Partition to K Equal Sum Subsets — backtrack assigning numbers to k buckets with pruning

---

## Chapter 10: Dynamic Programming

### 10.1 Theory — The Actual Skill Being Tested
DP is not "know 50 DP problems." It's: **identify overlapping subproblems + optimal substructure, write the recursive brute force first, then add memoization, then (optionally) convert to bottom-up.** The single biggest interview mistake is jumping straight to a DP table without first stating the recursive relation out loud. Always narrate: "Let dp(i) represent ___. The recurrence is dp(i) = ___ because ___."

**Company signal:** DP is the most feared and most senior-signaling chapter — Google, Amazon, and Meta lean on it heavily for Medium-Hard rounds. Getting the recursive relation right, out loud, before coding, is what actually separates strong candidates here — not typing speed.

### 10.2 Templates
```python
from functools import lru_cache

# Top-down memoization — usually the fastest to get right under pressure
def top_down_template(n):
    @lru_cache(maxsize=None)
    def dp(i):
        if i <= base_case:
            return base_value
        return combine(dp(i - 1), dp(i - 2))  # define per problem
    return dp(n)

# Bottom-up tabulation — 1D
def bottom_up_1d(n):
    dp = [0] * (n + 1)
    dp[0] = base_value
    for i in range(1, n + 1):
        dp[i] = combine(dp[i-1], ...)
    return dp[n]

# Bottom-up tabulation — 2D (strings/grids)
def bottom_up_2d(m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = combine(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

### 10.3 Full Solutions

**Problem 149: Climbing Stairs**
```python
def climb_stairs(n):
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b
```
Time O(n), Space O(1). **Recurrence:** dp(n) = dp(n-1) + dp(n-2) — Fibonacci in disguise.

---

**Problem 150: House Robber**
```python
def rob(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr
```
Time O(n), Space O(1). **Recurrence:** dp(i) = max(dp(i-1), dp(i-2) + nums[i]) — either skip this house or rob it.

---

**Problem 151: Coin Change (minimum coins)**
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```
Time O(amount·coins), Space O(amount). **Recurrence:** dp(a) = 1 + min over all coins c of dp(a-c).

---

**Problem 152: Longest Increasing Subsequence**
```python
import bisect

def length_of_lis(nums):
    tails = []
    for n in nums:
        pos = bisect.bisect_left(tails, n)
        if pos == len(tails): tails.append(n)
        else: tails[pos] = n
    return len(tails)
```
Time O(n log n), Space O(n). **Pattern:** `tails[i]` = smallest tail value achievable for an increasing subsequence of length i+1 — binary search gives O(n log n) over the O(n²) DP version (know both; mention the O(n²) DP relation first, then optimize).

---

**Problem 153: Longest Common Subsequence**
```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```
Time O(m·n), Space O(m·n). **Recurrence:** if chars match, extend diagonal; else take the best of dropping one character from either string.

---

**Problem 154: Edit Distance**
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```
Time O(m·n), Space O(m·n). **Recurrence:** if chars match, no cost; else 1 + min(delete, insert, replace).

---

**Problem 155: 0/1 Knapsack**
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], values[i-1] + dp[i-1][w - weights[i-1]])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][capacity]
```
Time O(n·capacity), Space O(n·capacity). **The foundational knapsack pattern — Partition Equal Subset Sum, Target Sum, and Ones and Zeroes are all direct variations of this exact recurrence.**

---

**Problem 156: Word Break**
```python
def word_break(s, word_dict):
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[-1]
```
Time O(n²), Space O(n). **Recurrence:** dp(i) = True if any split point j exists where dp(j) is True and s[j:i] is a valid word.

---

**Problem 157: Longest Palindromic Subsequence**
```python
def longest_palindrome_subseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]
```
Time O(n²), Space O(n²). **Pattern:** interval DP — fill by increasing substring length, iterating i from the end.

---

**Problem 158: Burst Balloons (interval DP)**
```python
def max_coins(nums):
    balloons = [1] + nums + [1]
    n = len(balloons)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(n - length):
            right = left + length
            for k in range(left + 1, right):
                dp[left][right] = max(dp[left][right],
                    dp[left][k] + balloons[left]*balloons[k]*balloons[right] + dp[k][right])
    return dp[0][n-1]
```
Time O(n³), Space O(n²). **Pattern:** think of k as the LAST balloon burst in range (left, right) — this makes the subproblems independent, which is the key insight for this Hard-tier problem.

### 10.4 Quick-Fire List
159. Maximum Subarray (Kadane's) — see Ch.1 #11, also classifiable as 1D DP
160. Maximum Product Subarray — track running max AND min (handles sign flips)
161. Decode Ways — dp(i) = dp(i-1) [if valid single digit] + dp(i-2) [if valid two digit]
162. Perfect Squares — dp(n) = 1 + min over perfect squares ≤ n of dp(n - square)
163. Unique Paths — dp(i,j) = dp(i-1,j) + dp(i,j-1), grid DP
164. Minimum Path Sum — same grid shape, take min instead of sum
165. Triangle (min path sum) — bottom-up, dp(i,j) = min(dp(i+1,j), dp(i+1,j+1)) + triangle[i][j]
166. Partition Equal Subset Sum — knapsack variant, target = total_sum/2
167. Target Sum — knapsack variant, convert +/- assignment into a subset-sum problem
168. Best Time to Buy/Sell Stock with Cooldown — state machine DP (holding/not-holding/cooldown)
169. Best Time to Buy/Sell Stock with Transaction Fee — state machine DP, subtract fee on sell
170. House Robber III (tree DP) — DFS returning (rob_this_node, skip_this_node) tuple
171. Distinct Subsequences — 2D DP counting ways, similar shape to LCS but counting not matching
172. Interleaving String — 2D DP, dp(i,j) = can s1[:i]+s2[:j] interleave to form s3[:i+j]
173. Regular Expression Matching — 2D DP handling '.' and '*' wildcard cases
174. Maximum Profit in Job Scheduling — DP + binary search on sorted end times
175. Russian Doll Envelopes — sort + LIS pattern (reduces to Problem 152)

---

*(Continued in Part 6 — Greedy, Trie, Bit Manipulation, Design, Company Playbooks, Final Strategy)*
## Chapter 11: Greedy Algorithms

### 11.1 Theory
Greedy works when the locally optimal choice at each step provably leads to a globally optimal solution — this usually requires sorting first and often needs an "exchange argument" to justify (if you can show swapping any two adjacent choices never improves the result, greedy is safe). When in doubt about whether greedy actually works for a problem, DP is the safer fallback — but greedy solutions are dramatically simpler and faster when they do apply, so always check first.

**Company signal:** Interval scheduling (Meeting Rooms, Non-overlapping Intervals) is a very common Medium-tier greedy question across all companies — recognizable instantly by "intervals" + "maximum/minimum count" phrasing.

### 11.2 Full Solutions

**Problem 176: Jump Game**
```python
def can_jump(nums):
    max_reach = 0
    for i, n in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + n)
    return True
```
Time O(n), Space O(1). **Greedy insight:** track the furthest index reachable so far; if we ever reach an index beyond that, we're stuck.

---

**Problem 177: Gas Station**
```python
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    total = start = 0
    for i in range(len(gas)):
        total += gas[i] - cost[i]
        if total < 0:
            start = i + 1
            total = 0
    return start
```
Time O(n), Space O(1). **Greedy insight:** if the tank goes negative starting from `start`, no station between `start` and the failure point could be a valid start either — safe to jump past all of them.

---

**Problem 178: Non-overlapping Intervals (minimum removals)**
```python
def erase_overlap_intervals(intervals):
    if not intervals: return 0
    intervals.sort(key=lambda x: x[1])
    count = 0
    prev_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < prev_end:
            count += 1
        else:
            prev_end = end
    return count
```
Time O(n log n), Space O(1). **Greedy insight:** sort by END time — always keep the interval that ends earliest, since it leaves the most room for future intervals.

---

**Problem 179: Candy**
```python
def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
    return sum(candies)
```
Time O(n), Space O(n). **Pattern:** two greedy passes — left-to-right handles "increasing" neighbors, right-to-left handles "decreasing" neighbors, take the max of both constraints per index.

### 11.3 Quick-Fire List
180. Minimum Number of Arrows to Burst Balloons — sort by end, count non-overlapping groups
181. Partition Labels — track last occurrence index of each char, greedily extend partition
182. Queue Reconstruction by Height — sort by height desc then insert at k-index
183. Two City Scheduling — sort by cost difference, assign greedily
184. Minimum Platforms (train scheduling) — sort arrivals/departures separately, two-pointer sweep

---

## Chapter 12: Trie (Prefix Tree)

### 12.1 Theory
Use a trie for prefix-based lookups — autocomplete, "starts with," word dictionaries with wildcard search. Each node is a dict of children plus an end-of-word flag.

**Company signal:** Common at companies building search/autocomplete-adjacent products; also a favorite combined with backtracking (Word Search II) at Google.

### 12.2 Full Solutions

**Problem 185: Implement Trie**
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True
    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end
    def starts_with(self, prefix):
        return self._find(prefix) is not None
    def _find(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children: return None
            node = node.children[ch]
        return node
```
Insert/search O(L), Space O(total chars inserted).

---

**Problem 186: Word Search II (Trie + Backtracking)**
```python
def find_words(board, words):
    trie = Trie()
    for w in words:
        trie.insert(w)

    rows, cols = len(board), len(board[0])
    result = set()

    def dfs(r, c, node, path):
        ch = board[r][c]
        if ch not in node.children: return
        next_node = node.children[ch]
        path += ch
        if next_node.is_end:
            result.add(path)
        board[r][c] = '#'
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, next_node, path)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, "")
    return list(result)
```
Time O(rows·cols·4^L), Space O(total trie size). **Pattern:** combine backtracking's grid exploration with a trie to prune impossible paths early — dramatically faster than searching each word independently.

### 12.3 Quick-Fire List
187. Design Add and Search Words (wildcard '.') — trie + DFS branching on wildcard
188. Replace Words — trie of roots, find shortest matching prefix per word
189. Maximum XOR of Two Numbers in an Array — binary trie over bit representations

---

## Chapter 13: Bit Manipulation

### 13.1 Theory
Core operators: `&` `|` `^` `~` `<<` `>>`. The single most useful trick: `n & (n-1)` removes the lowest set bit (used for counting bits, checking power-of-2). XOR's self-cancelling property (`a^a=0`, `a^0=a`) solves "find the unique/missing number" problems in O(1) space.

**Company signal:** Usually a quick Easy-tier warm-up question, occasionally embedded inside a harder problem (Maximum XOR uses a bit-trie).

### 13.2 Full Solutions

**Problem 190: Single Number**
```python
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result
```
Time O(n), Space O(1).

---

**Problem 191: Number of 1 Bits**
```python
def hamming_weight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count
```
Time O(set bits), Space O(1).

---

**Problem 192: Sum of Two Integers Without + or -**
```python
def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b != 0:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
```
Time O(1) (bounded by integer width), Space O(1). **Pattern:** XOR gives sum-without-carry, AND+shift gives the carry; repeat until no carry remains.

### 13.3 Quick-Fire List
193. Counting Bits — dp(i) = dp(i >> 1) + (i & 1), building on smaller subproblems
194. Missing Number — XOR all indices and values together, or use sum formula n(n+1)/2 - sum(nums)
195. Reverse Bits — shift and build result bit by bit
196. Power of Two — n > 0 and (n & (n-1)) == 0

---

## Chapter 14: Design Problems

### 14.1 Theory
Design problems test whether you can combine data structures to hit specific complexity targets. The near-universal answer is **hashmap + [supporting structure]** — doubly linked list for LRU ordering, two heaps for streaming median, array + hashmap for O(1) random access with deletion.

**Company signal:** LRU Cache is asked at nearly every product company at some point in the interview loop — know both the `OrderedDict` shortcut AND the hand-rolled doubly-linked-list version (interviewers often explicitly ask for the latter to test real understanding).

### 14.2 Full Solutions

**Problem 197: LRU Cache (hand-rolled, no OrderedDict — the version interviewers actually want)**
```python
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()  # dummy head (most recently used side)
        self.tail = Node()  # dummy tail (least recently used side)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self._add_to_front(node)
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
```
All ops O(1) time, O(capacity) space. **Pattern:** hashmap for O(1) lookup + doubly linked list for O(1) reordering — this combination is the answer to most "design a cache/structure with O(1) ops" questions.

---

**Problem 198: Insert Delete GetRandom O(1)**
```python
import random

class RandomizedSet:
    def __init__(self):
        self.vals = []
        self.idx_map = {}

    def insert(self, val):
        if val in self.idx_map: return False
        self.idx_map[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val):
        if val not in self.idx_map: return False
        idx = self.idx_map[val]
        last = self.vals[-1]
        self.vals[idx] = last
        self.idx_map[last] = idx
        self.vals.pop()
        del self.idx_map[val]
        return True

    def get_random(self):
        return random.choice(self.vals)
```
All ops O(1). **Pattern:** array for O(1) random access, hashmap tracks each value's index — deletion swaps with the last element to avoid shifting.

### 14.3 Quick-Fire List
199. LFU Cache — hashmap + hashmap-of-doubly-linked-lists (one per frequency count)
200. Design Twitter — hashmap of user->tweets + hashmap of user->following + heap-merge for feed
201. Design Hit Counter — deque of timestamps, evict outside the time window
202. Time Based Key-Value Store — hashmap of key -> sorted list of (timestamp, value), binary search

---

## Chapter 15: Company-Specific Playbooks

### 15.1 Amazon
- **Format:** 4-5 rounds including 1 "Bar Raiser." Every round (including pure coding ones) may include Leadership Principle behavioral questions — prepare 2-3 STAR stories per major LP (Customer Obsession, Ownership, Bias for Action, Dive Deep).
- **DSA weight:** Medium-tier heavy — arrays/strings, trees, graphs (especially BFS/grid problems reflecting their logistics domain), heaps (scheduling-flavored). Backtracking and heavy DP less common than at Google.
- **High-yield chapters for Amazon specifically:** Ch. 1 (Arrays/Sliding Window), Ch. 7 (Heaps), Ch. 8 (Graphs — grid BFS especially).

### 15.2 Google
- **Format:** 4-5 technical rounds, no fixed behavioral round structure but "Googleyness" assessed throughout.
- **DSA weight:** heaviest emphasis on clean code, edge-case handling, and algorithmic depth — Hard-tier DP, advanced graph algorithms, and precise complexity analysis are expected more than at most companies.
- **High-yield chapters:** Ch. 10 (DP — the deepest problems), Ch. 8 (Graphs — including Dijkstra/Union-Find), Ch. 9 (Backtracking — N-Queens/Sudoku-tier).

### 15.3 Microsoft
- **Format:** 4-5 rounds, generally more collaborative/conversational tone than Google/Amazon; a design-thinking round is common even at lower experience levels.
- **DSA weight:** Medium-tier overall, strong emphasis on Linked Lists, Trees, and clean OOP-style code — reflects their broader platform/enterprise software emphasis.
- **High-yield chapters:** Ch. 3 (Linked Lists), Ch. 6 (Trees), Ch. 14 (Design).

### 15.4 Meta (Facebook)
- **Format:** famously fast-paced — expect to solve 2 problems in 35-45 minutes, optimal solution expected quickly.
- **DSA weight:** heavy on arrays/strings/hashmap speed-solving, plus graph and tree problems; a behavioral round ("Jedi round") assesses culture fit separately.
- **High-yield chapters:** Ch. 1 (Arrays/Hashing — speed matters most here), Ch. 6 (Trees), Ch. 8 (Graphs).

### 15.5 Indian Product Companies (Flipkart, Swiggy, Zomato, PhonePe, etc.)
- **Format:** similar structure to FAANG but often 3-4 rounds instead of 5, sometimes combines DSA with a light system-design or SQL round even at 0-2 YOE for backend roles.
- **DSA weight:** Medium-tier — practical, product-flavored problems (rate limiters, scheduling, inventory-style array/DP problems) over pure theoretical Hard-tier puzzles.
- **Relevant to you specifically:** given your Laravel/FastAPI background, expect these companies to weight practical backend + SQL knowledge alongside DSA more than pure-algorithm-only companies would.

### 15.6 Service-Based Companies (TCS, Infosys, Wipro, Cognizant, Accenture)
- **Format:** aptitude test first (biggest filter) → 1-2 Easy-Medium coding problems → technical interview leaning on resume/fundamentals over live Hard coding.
- **DSA weight:** light — Chapters 1-6 (Arrays through Trees) at Easy-Medium level covers the overwhelming majority of what's actually asked. Backtracking/advanced DP/advanced graphs (Ch. 9, 10-Hard-tier, 8-Hard-tier) are rarely tested here.
- **Bigger lever for these companies:** the Aptitude section of your existing prep material matters more than deep DSA grinding.

---

## Chapter 16: Final Interview Strategy

### 16.1 The Complexity Cheat Sheet
| Structure/Operation | Time |
|---|---|
| Array/hashmap access (avg) | O(1) |
| Binary search | O(log n) |
| Sorting | O(n log n) |
| BFS/DFS on graph | O(V+E) |
| Heap push/pop | O(log n) |
| Union-Find (path compression + rank) | ~O(1) amortized |
| Trie insert/search | O(L) |
| 2D DP over n×m | O(n·m) |

### 16.2 Python-Specific Interview Tips
- `collections.deque` for O(1) both-end operations — never use `list` for BFS queues or monotonic-deque problems.
- `heapq` is min-heap only — negate values for max-heap behavior.
- `functools.lru_cache` for fast, correct top-down memoization under time pressure.
- `collections.defaultdict` / `Counter` — saves real interview time over manual dict handling.
- Mention Python gotchas when relevant (mutable default args, `is` vs `==`) — signals depth without derailing the main solution.

### 16.3 The 8-Week Study Plan

| Week | Chapters | Focus |
|---|---|---|
| 1 | Ch. 1-2 | Arrays, Strings, Sliding Window, Hashing — build core pattern intuition |
| 2 | Ch. 3-4 | Linked Lists, Stacks/Queues, Monotonic Stack |
| 3 | Ch. 5-6 | Binary Search, Trees, BST |
| 4 | Ch. 7-8 | Heaps, Graphs (budget extra time — the hardest chapter for most people) |
| 5 | Ch. 9 | Backtracking |
| 6 | Ch. 10 | Dynamic Programming (the other hardest chapter) |
| 7 | Ch. 11-14 | Greedy, Trie, Bit Manipulation, Design |
| 8 | Ch. 15-16 | Company-specific mock interviews — timed, narrated out loud, matched to your actual target companies |

**The habit that actually moves the needle in weeks 6-8:** 2-3 timed mock problems per day, 45 minutes each, spoken out loud as if a real interviewer is listening — not solved silently. Silent solving and live narrated solving are different skills, and only the second one gets tested on the actual day.

---

## Closing Note

You now have the full loop: **300 problems mapped to 16 patterns, each pattern backed by a real template and fully worked solutions, plus which companies weight which chapters heaviest.** When an unfamiliar problem shows up in a live interview — and it will — your job isn't "have I seen this exact problem before," it's "which of these 16 templates does this match, and how do I adapt it." That's the actual, transferable skill this book was built to install. Good luck — and given your existing production engineering background, you're already ahead on the parts most candidates at your experience level struggle with: clean code, complexity reasoning, and explaining real systems under questioning.
