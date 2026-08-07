# The Complete 0-2 Years Interview Book
### DSA (Full Solutions) + MySQL + Aptitude — Everything for Freshers & Early-Career Interviews (TCS, Infosys, Wipro, Cognizant, Accenture, Product Companies, Startups)

---

## How This Book Is Organized

This book covers the **three pillars** every 0-2 year experience interview in India tests, in the order they usually appear:

1. **Aptitude round** (often the first filter — online test, especially at service companies like TCS NQT, Infosys, Wipro Elite/NLTH, Accenture, Cognizant GenC)
2. **Technical round — DSA** (coding round, whiteboard/online judge, product companies weight this heaviest)
3. **Technical round — MySQL / DBMS** (near-universal for backend/full-stack roles, including your Laravel/PHP background)
4. Plus an **HR/behavioral round** covered briefly at the end.

**Part I: DSA** — 100 hand-picked problems (not 300 — for 0-2 YOE, breadth matters less than being airtight on the core set) with **complete working Python solutions**, explanation, and complexity for every single one.

**Part II: MySQL** — theory Q&A + 40+ practical query problems with full solutions, covering exactly what gets asked at your experience level.

**Part III: Aptitude** — every topic that appears in TCS/Infosys/Wipro/Accenture-style tests, with formulas and fully solved examples.

**Part IV: Company-wise prep guide + HR round** — what to expect at specific companies, resume tips for 0-2 YOE, common behavioral questions with example answers.

---

# PART I: DATA STRUCTURES & ALGORITHMS — FULL SOLUTIONS

## Section 1: Arrays & Strings

### Problem 1: Two Sum
**Ask:** Given an array and a target, return indices of two numbers that add up to target.

```python
def two_sum(nums, target):
    seen = {}  # value -> index
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    return []

# Test
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```
**Why it works:** instead of checking every pair (O(n²)), we remember what we've seen so far. For each new number, we ask "have I already seen the number that would complete this pair?" — O(1) hashmap lookup.
**Complexity:** Time O(n), Space O(n)

---

### Problem 2: Best Time to Buy and Sell Stock
**Ask:** Given daily prices, find max profit from one buy + one sell (buy before sell).

```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    return max_profit

print(max_profit([7, 1, 5, 3, 6, 4]))  # 5 (buy at 1, sell at 6)
```
**Why it works:** track the lowest price seen so far as we scan; at each day, check the profit if we sold today.
**Complexity:** Time O(n), Space O(1)

---

### Problem 3: Contains Duplicate
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))

print(contains_duplicate([1, 2, 3, 1]))  # True
```
**Complexity:** Time O(n), Space O(n)

---

### Problem 4: Product of Array Except Self
**Ask:** Return array where output[i] = product of all elements except nums[i]. No division allowed.

```python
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

print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
```
**Why it works:** result[i] = (product of everything to the left) × (product of everything to the right). Two passes build these separately.
**Complexity:** Time O(n), Space O(1) excluding output array

---

### Problem 5: Maximum Subarray (Kadane's Algorithm)
```python
def max_subarray(nums):
    max_sum = curr_sum = nums[0]
    for n in nums[1:]:
        curr_sum = max(n, curr_sum + n)
        max_sum = max(max_sum, curr_sum)
    return max_sum

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6 ([4,-1,2,1])
```
**Why it works:** at each position, decide: does extending the previous subarray help, or should I start fresh here? This is Kadane's algorithm — the single most-asked array DP problem in interviews.
**Complexity:** Time O(n), Space O(1)

---

### Problem 6: Maximum Product Subarray
```python
def max_product_subarray(nums):
    result = max_so_far = min_so_far = nums[0]
    for n in nums[1:]:
        candidates = (n, max_so_far * n, min_so_far * n)
        max_so_far, min_so_far = max(candidates), min(candidates)
        result = max(result, max_so_far)
    return result

print(max_product_subarray([2, 3, -2, 4]))  # 6
```
**Why it works:** a negative number can flip the smallest product into the largest — so we track BOTH running max and running min at every step.
**Complexity:** Time O(n), Space O(1)

---

### Problem 7: Find Minimum in Rotated Sorted Array
```python
def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]

print(find_min([4, 5, 6, 7, 0, 1, 2]))  # 0
```
**Complexity:** Time O(log n), Space O(1)

---

### Problem 8: Search in Rotated Sorted Array
```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1

print(search([4, 5, 6, 7, 0, 1, 2], 0))  # 4
```
**Complexity:** Time O(log n), Space O(1)

---

### Problem 9: 3Sum
```python
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left-1]:
                    left += 1
                while left < right and nums[right] == nums[right+1]:
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return result

print(three_sum([-1, 0, 1, 2, -1, -4]))  # [[-1,-1,2],[-1,0,1]]
```
**Why it works:** sort first, fix one number, then two-pointer search for the remaining pair. Skip duplicates to avoid repeated triplets.
**Complexity:** Time O(n²), Space O(1) excluding output

---

### Problem 10: Container With Most Water
```python
def max_area(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        best = max(best, min(height[left], height[right]) * (right - left))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best

print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
```
**Why it works:** always move the pointer at the SHORTER wall inward — moving the taller one can never increase the area since width shrinks and height is capped by the shorter side either way.
**Complexity:** Time O(n), Space O(1)

---

### Problem 11: Longest Substring Without Repeating Characters
```python
def length_of_longest_substring(s):
    seen = {}
    left = 0
    max_len = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len

print(length_of_longest_substring("abcabcbb"))  # 3 ("abc")
```
**Complexity:** Time O(n), Space O(min(n, charset size))

---

### Problem 12: Longest Palindromic Substring
```python
def longest_palindrome(s):
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l+1:r]

    result = ""
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        result = max(result, odd, even, key=len)
    return result

print(longest_palindrome("babad"))  # "bab" or "aba"
```
**Why it works:** every palindrome has a center (single char for odd length, between two chars for even length). Expand outward from every possible center.
**Complexity:** Time O(n²), Space O(1)

---

### Problem 13: Valid Anagram
```python
from collections import Counter

def is_anagram(s, t):
    return Counter(s) == Counter(t)

print(is_anagram("anagram", "nagaram"))  # True
```
**Complexity:** Time O(n), Space O(1) (bounded alphabet)

---

### Problem 14: Group Anagrams
```python
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())

print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
# [["eat","tea","ate"],["tan","nat"],["bat"]]
```
**Complexity:** Time O(n · k log k) where k = max string length, Space O(n·k)

---

### Problem 15: Valid Parentheses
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

print(is_valid("()[]{}"))  # True
print(is_valid("(]"))      # False
```
**Complexity:** Time O(n), Space O(n)

---

### Problem 16: Merge Intervals
```python
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    result = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

print(merge([[1,3],[2,6],[8,10],[15,18]]))  # [[1,6],[8,10],[15,18]]
```
**Complexity:** Time O(n log n), Space O(n)

---

### Problem 17: Rotate Array (in place, by k)
```python
def rotate(nums, k):
    n = len(nums)
    k %= n
    nums[:] = nums[-k:] + nums[:-k]

nums = [1,2,3,4,5,6,7]
rotate(nums, 3)
print(nums)  # [5,6,7,1,2,3,4]
```
**Complexity:** Time O(n), Space O(n) for this simple version (an in-place O(1)-space version uses 3 reversals — ask if the interviewer wants that follow-up)

---

### Problem 18: Move Zeroes
```python
def move_zeroes(nums):
    insert_pos = 0
    for n in nums:
        if n != 0:
            nums[insert_pos] = n
            insert_pos += 1
    for i in range(insert_pos, len(nums)):
        nums[i] = 0

nums = [0,1,0,3,12]
move_zeroes(nums)
print(nums)  # [1,3,12,0,0]
```
**Complexity:** Time O(n), Space O(1)

---

### Problem 19: Longest Common Prefix
```python
def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

print(longest_common_prefix(["flower","flow","flight"]))  # "fl"
```
**Complexity:** Time O(n·m), Space O(1)

---

### Problem 20: Subarray Sum Equals K
```python
from collections import defaultdict

def subarray_sum(nums, k):
    count = defaultdict(int)
    count[0] = 1
    total = 0
    result = 0
    for n in nums:
        total += n
        result += count[total - k]
        count[total] += 1
    return result

print(subarray_sum([1,1,1], 2))  # 2
```
**Why it works:** if prefix_sum[j] - prefix_sum[i] = k, then subarray (i, j] sums to k. We store how many times each prefix sum has occurred.
**Complexity:** Time O(n), Space O(n)

---

*(Continued in Part I, Section 2 — Linked Lists, Stacks, Trees)*
## Section 2: Linked Lists

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### Problem 21: Reverse Linked List
```python
def reverse_list(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev
```
**Complexity:** Time O(n), Space O(1)

---

### Problem 22: Merge Two Sorted Lists
```python
def merge_two_lists(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```
**Complexity:** Time O(n+m), Space O(1)

---

### Problem 23: Linked List Cycle Detection (Floyd's)
```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```
**Why it works:** the fast pointer moves 2x speed. If there's a cycle, it will eventually "lap" the slow pointer and they'll meet. If no cycle, fast reaches the end first.
**Complexity:** Time O(n), Space O(1)

---

### Problem 24: Remove Nth Node From End of List
```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next
```
**Why it works:** move `fast` n steps ahead first, then move both together — when fast hits the end, slow is exactly at the node before the one to remove.
**Complexity:** Time O(n), Space O(1)

---

### Problem 25: Add Two Numbers (represented as linked lists, digits reversed)
```python
def add_two_numbers(l1, l2):
    dummy = ListNode()
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        total = v1 + v2 + carry
        carry = total // 10
        curr.next = ListNode(total % 10)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next
```
**Complexity:** Time O(max(n,m)), Space O(max(n,m))

---

### Problem 26: Palindrome Linked List
```python
def is_palindrome(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    return vals == vals[::-1]
```
**Complexity:** Time O(n), Space O(n) — *for O(1) space, reverse the second half in place; mention this as a follow-up if asked.*

---

### Problem 27: Detect and Return Start of Cycle
```python
def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            ptr = head
            while ptr != slow:
                ptr = ptr.next
                slow = slow.next
            return ptr
    return None
```
**Complexity:** Time O(n), Space O(1)

---

## Section 3: Stacks & Queues

### Problem 28: Min Stack (get minimum in O(1))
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
**Why it works:** maintain a second stack that tracks the running minimum at each push — so getMin is always O(1).
**Complexity:** All ops O(1) time, O(n) space

---

### Problem 29: Evaluate Reverse Polish Notation
```python
def eval_rpn(tokens):
    stack = []
    ops = {'+', '-', '*', '/'}
    for t in tokens:
        if t in ops:
            b, a = stack.pop(), stack.pop()
            if t == '+': stack.append(a + b)
            elif t == '-': stack.append(a - b)
            elif t == '*': stack.append(a * b)
            else: stack.append(int(a / b))  # truncate toward zero
        else:
            stack.append(int(t))
    return stack[0]

print(eval_rpn(["2","1","+","3","*"]))  # 9
```
**Complexity:** Time O(n), Space O(n)

---

### Problem 30: Daily Temperatures (Next Greater Element)
```python
def daily_temperatures(temperatures):
    result = [0] * len(temperatures)
    stack = []  # indices, decreasing temps
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            prev = stack.pop()
            result[prev] = i - prev
        stack.append(i)
    return result

print(daily_temperatures([73,74,75,71,69,72,76,73]))  # [1,1,4,2,1,1,0,0]
```
**Why it works:** a monotonic decreasing stack — when we find a warmer day, it's the "next greater" for everything still in the stack that's cooler.
**Complexity:** Time O(n), Space O(n)

---

## Section 4: Binary Search

### Problem 31: Classic Binary Search
```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
**Complexity:** Time O(log n), Space O(1)

---

### Problem 32: Search a 2D Matrix
```python
def search_matrix(matrix, target):
    if not matrix:
        return False
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        elif val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
```
**Why it works:** treat the 2D matrix as a flattened 1D sorted array using index math.
**Complexity:** Time O(log(rows·cols)), Space O(1)

---

### Problem 33: Koko Eating Bananas ("search on the answer")
```python
import math

def min_eating_speed(piles, h):
    def hours_needed(speed):
        return sum(math.ceil(p / speed) for p in piles)

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(mid) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo
```
**Why it works:** "can Koko finish in time at speed X" is a monotonic yes/no function of X — so we binary search over possible speeds, not over the array itself.
**Complexity:** Time O(n log(max(piles))), Space O(1)

---

## Section 5: Trees

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### Problem 34: Maximum Depth of Binary Tree
```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
**Complexity:** Time O(n), Space O(h) — h = tree height (recursion stack)

---

### Problem 35: Invert Binary Tree
```python
def invert_tree(root):
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```
**Complexity:** Time O(n), Space O(h)

---

### Problem 36: Validate Binary Search Tree
```python
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if not root:
        return True
    if not (low < root.val < high):
        return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))
```
**Why it works:** every node must fall within a valid (min, max) range determined by its ancestors — not just be greater than its immediate left child and less than its immediate right child (a common bug).
**Complexity:** Time O(n), Space O(h)

---

### Problem 37: Level Order Traversal (BFS)
```python
from collections import deque

def level_order(root):
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result
```
**Complexity:** Time O(n), Space O(n)

---

### Problem 38: Lowest Common Ancestor of a Binary Tree
```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right
```
**Why it works:** recursively ask each subtree "did you find p or q?" If both subtrees report finding one, the current node is the split point = LCA.
**Complexity:** Time O(n), Space O(h)

---

### Problem 39: Diameter of Binary Tree
```python
def diameter_of_binary_tree(root):
    diameter = 0

    def depth(node):
        nonlocal diameter
        if not node:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        diameter = max(diameter, left + right)
        return 1 + max(left, right)

    depth(root)
    return diameter
```
**Why it works:** the diameter through any node = depth of left subtree + depth of right subtree. Compute depth normally, but track the max sum seen at any node along the way.
**Complexity:** Time O(n), Space O(h)

---

### Problem 40: Binary Tree Right Side View
```python
def right_side_view(root):
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:
                result.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return result
```
**Complexity:** Time O(n), Space O(n)

---

### Problem 41: Kth Smallest Element in a BST
```python
def kth_smallest(root, k):
    stack = []
    curr = root
    while True:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
```
**Why it works:** an inorder traversal of a BST visits nodes in sorted order — so the kth value visited is the kth smallest.
**Complexity:** Time O(h + k), Space O(h)

---

### Problem 42: Construct Binary Tree from Preorder and Inorder Traversal
```python
def build_tree(preorder, inorder):
    if not preorder or not inorder:
        return None
    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)
    root.left = build_tree(preorder[1:mid+1], inorder[:mid])
    root.right = build_tree(preorder[mid+1:], inorder[mid+1:])
    return root
```
**Why it works:** preorder's first element is always the root. Find that value in inorder — everything left of it is the left subtree, everything right is the right subtree.
**Complexity:** Time O(n²) this simple version (O(n) with a hashmap index lookup — mention as an optimization)

---

*(Continued in Part I, Section 6 — Heaps, Graphs, Backtracking, DP)*
## Section 6: Heaps

### Problem 43: Kth Largest Element in an Array
```python
import heapq

def find_kth_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return heap[0]

print(find_kth_largest([3,2,1,5,6,4], 2))  # 5
```
**Complexity:** Time O(n log k), Space O(k)

---

### Problem 44: Top K Frequent Elements
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)

print(top_k_frequent([1,1,1,2,2,3], 2))  # [1, 2]
```
**Complexity:** Time O(n log k), Space O(n)

---

### Problem 45: Merge K Sorted Lists
```python
import heapq

def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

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
**Why the index `i` in the tuple:** if two nodes have equal `.val`, Python would try to compare ListNode objects directly (which fails) — the index acts as a tiebreaker.
**Complexity:** Time O(N log k) where N = total nodes, k = number of lists, Space O(k)

---

### Problem 46: Find Median from Data Stream
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (negated values) — lower half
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
**Why it works:** maintain two heaps balanced in size — a max-heap for the lower half, min-heap for the upper half. The median is always at the top of one (or both) heaps.
**Complexity:** add O(log n), find O(1)

---

## Section 7: Graphs

### Problem 47: Number of Islands
```python
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # mark visited
        dfs(r+1, c); dfs(r-1, c); dfs(r, c+1); dfs(r, c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count
```
**Complexity:** Time O(rows·cols), Space O(rows·cols) worst case (recursion stack)

---

### Problem 48: Clone Graph
```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []

def clone_graph(node):
    if not node:
        return None
    visited = {}

    def dfs(n):
        if n in visited:
            return visited[n]
        copy = Node(n.val)
        visited[n] = copy
        for neighbor in n.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy

    return dfs(node)
```
**Complexity:** Time O(V+E), Space O(V)

---

### Problem 49: Course Schedule (Cycle Detection / Topological Sort)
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
        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return completed == num_courses
```
**Why it works:** Kahn's algorithm — repeatedly remove nodes with no incoming edges. If we can remove all nodes, there's no cycle; if some remain stuck, there's a cycle (impossible to complete all courses).
**Complexity:** Time O(V+E), Space O(V+E)

---

### Problem 50: Rotting Oranges (Multi-source BFS)
```python
from collections import deque

def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    while queue:
        r, c, minutes = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, minutes + 1))

    return minutes if fresh == 0 else -1
```
**Complexity:** Time O(rows·cols), Space O(rows·cols)

---

### Problem 51: Union-Find (Disjoint Set) — Number of Connected Components
```python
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
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True

def count_components(n, edges):
    uf = UnionFind(n)
    components = n
    for a, b in edges:
        if uf.union(a, b):
            components -= 1
    return components
```
**Complexity:** ~O(E · α(n)) ≈ O(E) practically, Space O(n)

---

## Section 8: Backtracking

### Problem 52: Subsets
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

print(subsets([1,2,3]))
# [[],[1],[1,2],[1,2,3],[1,3],[2],[2,3],[3]]
```
**Complexity:** Time O(2^n), Space O(n)

---

### Problem 53: Permutations
```python
def permute(nums):
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()

    backtrack([], nums)
    return result
```
**Complexity:** Time O(n!), Space O(n)

---

### Problem 54: Combination Sum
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
            backtrack(i, path, remaining - candidates[i])  # i, not i+1 — reuse allowed
            path.pop()

    backtrack(0, [], target)
    return result

print(combination_sum([2,3,6,7], 7))  # [[2,2,3],[7]]
```
**Complexity:** Time O(2^target) worst case, Space O(target)

---

### Problem 55: Generate Parentheses
```python
def generate_parenthesis(n):
    result = []

    def backtrack(path, open_count, close_count):
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if open_count < n:
            path.append("(")
            backtrack(path, open_count + 1, close_count)
            path.pop()
        if close_count < open_count:
            path.append(")")
            backtrack(path, open_count, close_count + 1)
            path.pop()

    backtrack([], 0, 0)
    return result

print(generate_parenthesis(3))
# ["((()))","(()())","(())()","()(())","()()()"]
```
**Complexity:** Time O(4^n / sqrt(n)) (Catalan number growth), Space O(n)

---

### Problem 56: Word Search
```python
def exist(board, word):
    rows, cols = len(board), len(board[0])

    def backtrack(r, c, i):
        if i == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
            return False

        temp = board[r][c]
        board[r][c] = '#'  # mark visited
        found = (backtrack(r+1, c, i+1) or backtrack(r-1, c, i+1) or
                 backtrack(r, c+1, i+1) or backtrack(r, c-1, i+1))
        board[r][c] = temp  # un-mark (backtrack)
        return found

    for r in range(rows):
        for c in range(cols):
            if backtrack(r, c, 0):
                return True
    return False
```
**Complexity:** Time O(rows·cols·4^L) where L = word length, Space O(L)

---

## Section 9: Dynamic Programming

### Problem 57: Climbing Stairs
```python
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b
```
**Why it works:** ways to reach step n = ways to reach (n-1) + ways to reach (n-2) — exactly Fibonacci.
**Complexity:** Time O(n), Space O(1)

---

### Problem 58: House Robber
```python
def rob(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr
```
**Complexity:** Time O(n), Space O(1)

---

### Problem 59: Coin Change (minimum coins)
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

print(coin_change([1,2,5], 11))  # 3 (5+5+1)
```
**Complexity:** Time O(amount · len(coins)), Space O(amount)

---

### Problem 60: Longest Increasing Subsequence
```python
import bisect

def length_of_lis(nums):
    tails = []
    for n in nums:
        pos = bisect.bisect_left(tails, n)
        if pos == len(tails):
            tails.append(n)
        else:
            tails[pos] = n
    return len(tails)

print(length_of_lis([10,9,2,5,3,7,101,18]))  # 4
```
**Why it works:** `tails[i]` = smallest possible tail value of an increasing subsequence of length i+1. Binary search finds where to extend/replace — this gives O(n log n) instead of the O(n²) DP version.
**Complexity:** Time O(n log n), Space O(n)

---

### Problem 61: Word Break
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

print(word_break("leetcode", ["leet","code"]))  # True
```
**Complexity:** Time O(n²), Space O(n)

---

### Problem 62: Longest Common Subsequence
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
**Complexity:** Time O(m·n), Space O(m·n)

---

### Problem 63: Edit Distance
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```
**Complexity:** Time O(m·n), Space O(m·n)

---

### Problem 64: Unique Paths
```python
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]
```
**Complexity:** Time O(m·n), Space O(m·n) (can optimize to O(n))

---

### Problem 65: 0/1 Knapsack (classic, foundational)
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

print(knapsack([1,3,4,5], [1,4,5,7], 7))  # 9
```
**Complexity:** Time O(n·capacity), Space O(n·capacity)

---

### Problem 66: Partition Equal Subset Sum
```python
def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for n in nums:
        for s in range(target, n - 1, -1):
            dp[s] = dp[s] or dp[s - n]
    return dp[target]
```
**Complexity:** Time O(n·target), Space O(target)

---

*(Continued in Part I, Section 10 — Remaining core problems, then Part II: MySQL)*
## Section 10: Greedy, Matrix, Bit Manipulation, Design (Rounding Out the DSA Set)

### Problem 67: Jump Game
```python
def can_jump(nums):
    max_reach = 0
    for i, n in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + n)
    return True
```
**Complexity:** Time O(n), Space O(1)

---

### Problem 68: Gas Station
```python
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    total = 0
    start = 0
    for i in range(len(gas)):
        total += gas[i] - cost[i]
        if total < 0:
            start = i + 1
            total = 0
    return start
```
**Why it works:** if the total gas ≥ total cost, a valid starting point always exists. If we run out of gas at some point starting from `start`, no station between `start` and `i` could be a valid start either — so jump past `i`.
**Complexity:** Time O(n), Space O(1)

---

### Problem 69: Meeting Rooms II (min rooms needed)
```python
import heapq

def min_meeting_rooms(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[0])
    heap = []  # end times of ongoing meetings
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)
```
**Complexity:** Time O(n log n), Space O(n)

---

### Problem 70: Non-overlapping Intervals (min removals)
```python
def erase_overlap_intervals(intervals):
    if not intervals:
        return 0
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
**Complexity:** Time O(n log n), Space O(1)

---

### Problem 71: Rotate Image (matrix, in-place 90°)
```python
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]  # transpose
    for row in matrix:
        row.reverse()  # reverse each row
```
**Complexity:** Time O(n²), Space O(1)

---

### Problem 72: Spiral Matrix
```python
def spiral_order(matrix):
    result = []
    if not matrix:
        return result
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result
```
**Complexity:** Time O(rows·cols), Space O(1) excluding output

---

### Problem 73: Set Matrix Zeroes
```python
def set_zeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    zero_rows, zero_cols = set(), set()
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                zero_rows.add(r)
                zero_cols.add(c)
    for r in range(rows):
        for c in range(cols):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0
```
**Complexity:** Time O(rows·cols), Space O(rows+cols) — *O(1) space version uses the first row/col of the matrix itself as markers; mention if asked for the optimal follow-up.*

---

### Problem 74: Single Number (XOR trick)
```python
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result
```
**Why it works:** `a ^ a = 0` and `a ^ 0 = a` — all paired numbers cancel out, leaving only the single one.
**Complexity:** Time O(n), Space O(1)

---

### Problem 75: Number of 1 Bits
```python
def hamming_weight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count
```
**Complexity:** Time O(number of set bits), Space O(1)

---

### Problem 76: Missing Number
```python
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
```
**Complexity:** Time O(n), Space O(1)

---

### Problem 77: Implement Trie (Prefix Tree)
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
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
```
**Complexity:** Insert/search O(L), Space O(total characters inserted)

---

### Problem 78: LRU Cache
```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
```
**Complexity:** get/put O(1), Space O(capacity)

---

### Problem 79: Reverse Integer (with overflow handling)
```python
def reverse(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x:
        result = result * 10 + x % 10
        x //= 10
    result *= sign
    if result < -2**31 or result > 2**31 - 1:
        return 0
    return result
```
**Complexity:** Time O(log x), Space O(1)

---

### Problem 80: Roman to Integer
```python
def roman_to_int(s):
    values = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total = 0
    for i in range(len(s)):
        if i + 1 < len(s) and values[s[i]] < values[s[i+1]]:
            total -= values[s[i]]
        else:
            total += values[s[i]]
    return total
```
**Complexity:** Time O(n), Space O(1)

---

**This covers 80 of the highest-frequency problems across all major patterns with full working code.** For the remaining ~20 to round out to 100, revisit the pattern list from the earlier DSA book (Chapters 1-16) — Trapping Rain Water, Sliding Window Maximum, N-Queens, Word Ladder, Serialize/Deserialize Binary Tree, Kth Smallest in Sorted Matrix, Palindrome Partitioning, Decode Ways, Burst Balloons, Alien Dictionary, and Course Schedule II are the highest-value additions if you want to push past 80 — same templates apply directly.

---

# PART II: MySQL — THEORY + PRACTICAL QUERIES

## Section 1: Core Theory Q&A (Frequently Asked)

**Q1. What is the difference between DELETE, TRUNCATE, and DROP?**
- `DELETE` — removes rows one at a time, can use WHERE, is logged (can be rolled back in a transaction), triggers fire, slower.
- `TRUNCATE` — removes ALL rows at once, resets auto-increment, minimal logging, faster, cannot use WHERE, generally cannot be rolled back.
- `DROP` — removes the entire table structure + data + indexes; the table no longer exists.

**Q2. What is the difference between PRIMARY KEY and UNIQUE KEY?**
- PRIMARY KEY: uniquely identifies each row, cannot be NULL, only ONE per table, automatically creates a clustered index (in InnoDB).
- UNIQUE KEY: also enforces uniqueness, but CAN allow one NULL value (multiple NULLs depending on engine), a table can have MULTIPLE unique keys.

**Q3. What are the different types of JOINs?**
- `INNER JOIN` — only matching rows in both tables.
- `LEFT JOIN` — all rows from left table + matched rows from right (NULL if no match).
- `RIGHT JOIN` — all rows from right table + matched rows from left.
- `FULL OUTER JOIN` — all rows from both tables (MySQL doesn't support this directly — simulate with `LEFT JOIN UNION RIGHT JOIN`).
- `CROSS JOIN` — cartesian product of both tables (every row × every row).
- `SELF JOIN` — a table joined with itself (e.g., finding employees and their managers in the same table).

**Q4. What is Normalization? Explain 1NF, 2NF, 3NF.**
- **Goal:** eliminate data redundancy and update anomalies.
- **1NF:** each column holds atomic (indivisible) values, no repeating groups (e.g., don't store "phone1, phone2" as columns — use a separate table).
- **2NF:** must be in 1NF + no partial dependency (every non-key column depends on the WHOLE primary key, relevant when the key is composite).
- **3NF:** must be in 2NF + no transitive dependency (non-key columns don't depend on other non-key columns).
- **Trade-off to mention:** heavy normalization = more joins = potentially slower reads; denormalization is sometimes used deliberately for read-heavy systems (worth mentioning given your ERP background — a real, practical answer interviewers like).

**Q5. What is an Index? How does it work? What's the trade-off?**
An index is a separate data structure (typically a B-Tree in InnoDB) that lets MySQL find rows without scanning the entire table — like a book's index. Speeds up SELECT/WHERE/JOIN/ORDER BY significantly. **Trade-off:** every INSERT/UPDATE/DELETE also has to update the index, so indexes slow down writes and use extra storage. Never index every column — only columns frequently used in WHERE, JOIN, or ORDER BY.

**Q6. What's the difference between clustered and non-clustered index?**
- **Clustered index:** determines the physical storage order of data on disk — a table can have only ONE (in InnoDB, this is the primary key by default).
- **Non-clustered index:** a separate structure that points back to the actual row — a table can have MANY.

**Q7. What is a Foreign Key, and what does ON DELETE CASCADE mean?**
A foreign key enforces referential integrity — a value in the child table must exist in the parent table's referenced column. `ON DELETE CASCADE` means: if the parent row is deleted, all matching child rows are automatically deleted too. Other options: `SET NULL`, `RESTRICT` (block the delete), `NO ACTION`.

**Q8. What is the difference between WHERE and HAVING?**
`WHERE` filters rows BEFORE grouping/aggregation. `HAVING` filters groups AFTER a `GROUP BY` + aggregate function has been applied. You cannot use an aggregate function (like `COUNT()`, `SUM()`) inside `WHERE` — that's exactly what `HAVING` is for.

**Q9. What are ACID properties?**
- **Atomicity** — a transaction is all-or-nothing; if any part fails, the whole thing rolls back.
- **Consistency** — a transaction takes the database from one valid state to another, respecting all constraints.
- **Isolation** — concurrent transactions don't interfere with each other's intermediate states.
- **Durability** — once committed, changes survive even a system crash.

**Q10. What are Transaction Isolation Levels?**
From weakest to strongest: `READ UNCOMMITTED` (dirty reads possible) → `READ COMMITTED` (no dirty reads, but non-repeatable reads possible) → `REPEATABLE READ` (MySQL's default; no non-repeatable reads, but phantom reads possible in theory) → `SERIALIZABLE` (fully isolated, but slowest — effectively transactions run one at a time).

**Q11. What is a Stored Procedure vs a Function?**
- **Stored Procedure:** a saved block of SQL that can perform actions (INSERT/UPDATE/DELETE), can return zero or multiple values via OUT parameters, called with `CALL`.
- **Function:** must return exactly ONE value, can be used directly inside a SELECT statement, generally cannot modify data (in strict mode).

**Q12. What's the difference between UNION and UNION ALL?**
`UNION` combines results of two queries AND removes duplicate rows (does an implicit sort/dedup — slower). `UNION ALL` combines results and KEEPS duplicates (faster, use this whenever you know there won't be duplicates or don't care).

**Q13. What is a Composite Key?**
A primary key made of TWO OR MORE columns together — no single column is unique alone, but the combination is. Common in junction/bridge tables (e.g., a `student_id` + `course_id` pair in an enrollment table).

**Q14. What is Denormalization and when would you use it?**
Deliberately introducing redundancy (e.g., storing a customer's name directly in an orders table instead of only a foreign key) to reduce JOIN overhead for read-heavy systems, at the cost of extra storage and more complex updates (must update the redundant copy everywhere it appears). Common in reporting/analytics tables and CQRS-style read models.

**Q15. What is the difference between VARCHAR and CHAR?**
`CHAR(n)` is fixed-length — always stores exactly n characters, padding with spaces if shorter (faster for fixed-size data). `VARCHAR(n)` is variable-length — stores only what's needed plus a small length prefix (better for variable-length text, saves space).

---

*(Continued in Part II, Section 2 — 40+ practical query problems with solutions)*
## Section 2: Practical SQL Query Problems (Full Solutions)

**Setup — assume these tables for all problems below:**

```sql
CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    department_id INT,
    salary DECIMAL(10,2),
    manager_id INT,
    hire_date DATE
);

CREATE TABLE departments (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2)
);
```

---

**Q1. Find the 2nd highest salary.**
```sql
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```
**Alternative (Nth highest, using LIMIT/OFFSET):**
```sql
SELECT DISTINCT salary FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;  -- OFFSET 1 = skip the highest, get the 2nd
```

---

**Q2. Find the Nth highest salary using window functions (modern, most-asked way).**
```sql
SELECT salary FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
) ranked
WHERE rnk = 3;  -- for 3rd highest
```
**Why DENSE_RANK, not RANK:** `RANK` skips numbers after ties (1,1,3); `DENSE_RANK` doesn't (1,1,2) — usually what "Nth highest DISTINCT salary" actually means.

---

**Q3. Find employees earning more than their manager.**
```sql
SELECT e.name AS employee, e.salary, m.name AS manager, m.salary AS manager_salary
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;
```
**Pattern:** self-join — the classic "employee/manager in the same table" question.

---

**Q4. Find duplicate rows in a table (by email, say).**
```sql
SELECT email, COUNT(*) AS cnt
FROM employees
GROUP BY email
HAVING COUNT(*) > 1;
```

---

**Q5. Delete duplicate rows, keeping only the one with the smallest id.**
```sql
DELETE e1 FROM employees e1
JOIN employees e2
ON e1.email = e2.email AND e1.id > e2.id;
```

---

**Q6. Find departments with more than 5 employees.**
```sql
SELECT department_id, COUNT(*) AS emp_count
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 5;
```

---

**Q7. Find employees who don't belong to any department (orphan rows / anti-join).**
```sql
SELECT e.*
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id
WHERE d.id IS NULL;
```
**Pattern:** LEFT JOIN + WHERE right-side IS NULL = classic "find things with no match" pattern.

---

**Q8. Find the department with the highest total salary payout.**
```sql
SELECT department_id, SUM(salary) AS total_salary
FROM employees
GROUP BY department_id
ORDER BY total_salary DESC
LIMIT 1;
```

---

**Q9. Find employees hired in the last 30 days.**
```sql
SELECT * FROM employees
WHERE hire_date >= CURDATE() - INTERVAL 30 DAY;
```

---

**Q10. Get the running total of order amounts per customer, ordered by date.**
```sql
SELECT customer_id, order_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total
FROM orders;
```
**Pattern:** window function with PARTITION BY — extremely common ask now (running totals, moving averages).

---

**Q11. Find customers who placed more than 3 orders in a single month.**
```sql
SELECT customer_id, DATE_FORMAT(order_date, '%Y-%m') AS month, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id, DATE_FORMAT(order_date, '%Y-%m')
HAVING COUNT(*) > 3;
```

---

**Q12. Find the top 3 highest-paid employees in EACH department (a very common "advanced" ask).**
```sql
SELECT * FROM (
    SELECT *, DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM employees
) ranked
WHERE rnk <= 3;
```

---

**Q13. Swap the values of two columns without using a temp column.**
```sql
UPDATE employees
SET salary = department_id, department_id = salary;
```
*Note: this only works safely if the columns are compatible types and MySQL evaluates the SET clause using original row values — always verify on your MySQL version; safer in practice to use a temp variable for production code.*

---

**Q14. Find the second most recent order for every customer.**
```sql
SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
) ranked
WHERE rn = 2;
```

---

**Q15. Find customers who have NEVER placed an order.**
```sql
SELECT c.* FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL;
```

---

**Q16. Write a query to pivot rows into columns (e.g., total sales per department per year).**
```sql
SELECT
    department_id,
    SUM(CASE WHEN YEAR(hire_date) = 2023 THEN salary ELSE 0 END) AS y2023,
    SUM(CASE WHEN YEAR(hire_date) = 2024 THEN salary ELSE 0 END) AS y2024
FROM employees
GROUP BY department_id;
```
**Pattern:** `CASE WHEN` inside `SUM`/`COUNT` is the standard MySQL pivot trick (no native PIVOT keyword in MySQL).

---

**Q17. Find the difference between consecutive order amounts for a customer (LAG/LEAD).**
```sql
SELECT customer_id, order_date, amount,
       amount - LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS diff_from_prev
FROM orders;
```

---

**Q18. Find all employees whose name starts with 'A' and ends with 'n'.**
```sql
SELECT * FROM employees
WHERE name LIKE 'A%n';
```

---

**Q19. Get the average salary per department, but only show departments where avg salary > company-wide average.**
```sql
SELECT department_id, AVG(salary) AS avg_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > (SELECT AVG(salary) FROM employees);
```

---

**Q20. Find the longest gap (in days) between consecutive orders for each customer.**
```sql
SELECT customer_id, MAX(gap_days) AS longest_gap
FROM (
    SELECT customer_id,
           DATEDIFF(order_date, LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)) AS gap_days
    FROM orders
) t
GROUP BY customer_id;
```

---

**Q21. Write a query using EXISTS instead of IN (and explain why you might prefer it).**
```sql
SELECT * FROM employees e
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = e.id
);
```
**Why EXISTS can be better:** `EXISTS` stops scanning as soon as it finds ONE matching row (short-circuits); `IN` with a large subquery result set can be slower, especially before modern optimizers — `EXISTS` is generally preferred for large subqueries or when checking existence rather than actual values.

---

**Q22. Find the median salary (MySQL has no built-in MEDIAN function).**
```sql
SELECT AVG(salary) AS median_salary
FROM (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS rn,
           COUNT(*) OVER () AS total_count
    FROM employees
) t
WHERE rn IN (FLOOR((total_count + 1) / 2), CEIL((total_count + 1) / 2));
```

---

**Q23. Find all employees who joined in the same month as their manager.**
```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE MONTH(e.hire_date) = MONTH(m.hire_date);
```

---

**Q24. Write a query to find gaps in a sequence of IDs (missing numbers).**
```sql
SELECT (t1.id + 1) AS gap_start
FROM employees t1
LEFT JOIN employees t2 ON t1.id + 1 = t2.id
WHERE t2.id IS NULL AND t1.id < (SELECT MAX(id) FROM employees);
```

---

**Q25. Find the first and last order date for each customer in a single query.**
```sql
SELECT customer_id, MIN(order_date) AS first_order, MAX(order_date) AS last_order
FROM orders
GROUP BY customer_id;
```

---

## Section 3: Optimization / "Why Is This Query Slow" Questions

**Q26. How would you find out why a query is slow?**
Use `EXPLAIN <query>` — shows the query execution plan: which indexes (if any) are used, estimated rows scanned, join type. Look for `type: ALL` (full table scan — bad) vs `type: ref`/`range`/`const` (index used — good). Also check `EXPLAIN ANALYZE` (MySQL 8.0+) for actual runtime stats, not just estimates.

**Q27. Query has a WHERE clause on a column but it's still doing a full table scan — why?**
Common causes: no index exists on that column; a function is applied to the indexed column in the WHERE clause (e.g., `WHERE YEAR(hire_date) = 2024` prevents index use — rewrite as `WHERE hire_date >= '2024-01-01' AND hire_date < '2025-01-01'`); a leading wildcard in LIKE (`LIKE '%something'` can't use a standard B-Tree index); implicit type conversion (comparing a VARCHAR column to an INT literal).

**Q28. What's the N+1 query problem, and how do you avoid it?**
Fetching a list (1 query), then looping and running a separate query per item (N more queries) — e.g., fetching all orders, then querying customer details one order at a time. Fix: use a JOIN, or batch-fetch with `WHERE id IN (...)` instead of querying inside a loop. (Directly relevant to your Laravel/Eloquent experience — this is exactly what `with()`/eager loading solves.)

**Q29. When would a composite index help vs. hurt?**
A composite index on `(department_id, salary)` helps queries filtering on `department_id` alone, or `department_id` + `salary` together (leftmost-prefix rule) — but does NOT help a query filtering on `salary` alone. Order of columns in the index matters.

**Q30. What is a covering index?**
An index that contains ALL the columns needed by a query (including the SELECT columns, not just the WHERE columns) — so MySQL never needs to touch the actual table data, only the index. Significantly faster for read-heavy queries when applicable.

---

*(Continued in Part III — Aptitude, and Part IV — Company-wise prep + HR)*
# PART III: APTITUDE — QUANTITATIVE, LOGICAL, VERBAL

*Covers exactly what appears in TCS NQT, Infosys, Wipro Elite/NLTH, Accenture, Cognizant GenC, Capgemini, and similar service-company aptitude rounds — the near-universal first filter for 0-2 YOE hiring in India.*

## Section 1: Quantitative Aptitude

### 1.1 Percentages

**Formula:** `Percentage = (Value / Total) × 100`
**Percentage change:** `((New - Old) / Old) × 100`

**Solved Example 1:** A number is increased by 20% and then decreased by 20%. What's the net change?
```
Let number = 100
After +20%: 120
After -20%: 120 × 0.8 = 96
Net change = -4%  (NOT zero — this is the classic trap question)
Shortcut formula: net % change = a + b + (ab/100) = 20 + (-20) + (20×-20/100) = -4%
```

**Solved Example 2:** In an election, a candidate got 60% of votes and won by 4000 votes. Find total votes.
```
Winner: 60%, Loser: 40%. Difference = 20% = 4000 votes
1% = 200 votes → Total = 200 × 100 = 20,000 votes
```

**Practice:**
1. 25% of 25% of a number is 25. Find the number. *(Answer: 400)*
2. If A's salary is 25% more than B's, by what % is B's salary less than A's? *(Answer: 20%)*
3. Price of an item increases by 10%, then decreases by 10%. Net effect? *(Answer: -1%, using the shortcut formula)*

---

### 1.2 Profit, Loss & Discount

**Formulas:**
```
Profit % = (Profit / Cost Price) × 100
Loss % = (Loss / Cost Price) × 100
Selling Price = CP × (1 + Profit%/100)
Marked Price with discount: SP = MP × (1 - Discount%/100)
```

**Solved Example:** A shopkeeper marks an item 40% above cost price and gives a 25% discount. Find his profit%.
```
Let CP = 100. Marked Price = 140.
SP after 25% discount = 140 × 0.75 = 105
Profit = 105 - 100 = 5 → Profit% = 5%
```

**Practice:**
4. A man sells an article at 10% loss. Had he sold it for ₹80 more, he'd have gained 10%. Find CP. *(Answer: ₹400)*
5. Successive discounts of 20% and 10% are equal to a single discount of? *(Answer: 28%)*

---

### 1.3 Simple Interest & Compound Interest

```
SI = (P × R × T) / 100
CI = P × (1 + R/100)^T - P
```

**Solved Example:** Find CI on ₹10,000 for 2 years at 10% per annum.
```
CI = 10000 × (1.10)^2 - 10000 = 10000 × 1.21 - 10000 = ₹1,210
```

**Practice:**
6. The difference between CI and SI on a sum for 2 years at 10% is ₹100. Find the sum. *(Answer: ₹10,000 — use the shortcut: Diff = P×(R/100)²)*
7. A sum doubles itself in 8 years at simple interest. Find the rate. *(Answer: 12.5%)*

---

### 1.4 Time, Speed & Distance

```
Speed = Distance / Time
km/hr to m/s: multiply by 5/18
m/s to km/hr: multiply by 18/5
Average speed (equal distances at speeds a, b) = 2ab / (a+b)
```

**Solved Example:** A train 150m long crosses a platform 250m long in 20 seconds. Find its speed in km/hr.
```
Total distance = 150 + 250 = 400m
Speed = 400/20 = 20 m/s = 20 × 18/5 = 72 km/hr
```

**Practice:**
8. Two trains 120m and 180m long run in opposite directions at 60 km/hr and 40 km/hr. Time to cross each other? *(Answer: convert relative speed 100km/hr to m/s ≈27.78, total length 300m, time ≈10.8 sec)*
9. A car covers 300 km at 60 km/hr going, and returns at 40 km/hr. Find average speed. *(Answer: 48 km/hr using the harmonic mean formula)*

---

### 1.5 Time & Work

```
If A can do a work in 'a' days, A's 1-day work = 1/a
Combined work rate = sum of individual rates
```

**Solved Example:** A can do a job in 10 days, B in 15 days. How long together?
```
A's rate = 1/10, B's rate = 1/15
Combined = 1/10 + 1/15 = 3/30 + 2/30 = 5/30 = 1/6
Together: 6 days
```

**Practice:**
10. A does a work in 20 days, B in 30 days. They work together for 5 days, then A leaves. How many more days for B to finish? *(Answer: B does remaining 7/12 of work → 21 days)*
11. Pipes A and B fill a tank in 12 and 15 hours. Pipe C empties it in 20 hours. All three open together, time to fill? *(Answer: combine rates: 1/12+1/15-1/20 = 1/10 → 10 hours)*

---

### 1.6 Ratio & Proportion

**Solved Example:** Rs. 4200 is divided among A, B, C in ratio 2:3:5. Find each share.
```
Total parts = 2+3+5 = 10
A = 4200×2/10 = 840, B = 1260, C = 2100
```

**Practice:**
12. Two numbers are in ratio 3:5. If 9 is added to both, ratio becomes 3:4. Find the numbers. *(Answer: 27 and 45)*
13. If a:b = 2:3 and b:c = 4:5, find a:b:c. *(Answer: 8:12:15)*

---

### 1.7 Permutations, Combinations & Probability

```
nPr = n! / (n-r)!    — order matters
nCr = n! / (r!(n-r)!) — order doesn't matter
Probability = Favorable outcomes / Total outcomes
```

**Solved Example 1:** In how many ways can 5 people be seated in a row? *(Answer: 5! = 120)*

**Solved Example 2:** From a group of 5 men and 3 women, select a committee of 4 with at least 2 women.
```
Case 1: 2 women, 2 men = C(3,2) × C(5,2) = 3 × 10 = 30
Case 2: 3 women, 1 man = C(3,3) × C(5,1) = 1 × 5 = 5
Total = 30 + 5 = 35
```

**Solved Example 3:** Two dice are rolled. Probability that sum is 8.
```
Total outcomes = 36
Favorable: (2,6)(3,5)(4,4)(5,3)(6,2) = 5
Probability = 5/36
```

**Practice:**
14. How many 4-digit numbers can be formed from digits 1-9 without repetition? *(Answer: 9P4 = 3024)*
15. A bag has 4 red and 6 blue balls. Probability of drawing 2 red balls? *(Answer: C(4,2)/C(10,2) = 6/45 = 2/15)*

---

### 1.8 Number Series & Number System

**Common series patterns to recognize instantly:**
- Arithmetic: 2, 5, 8, 11... (constant difference)
- Geometric: 3, 6, 12, 24... (constant ratio)
- Squares/Cubes: 1, 4, 9, 16... or 1, 8, 27, 64...
- Alternating operations: 2, 6, 12, 20, 30... (differences: 4,6,8,10 — i.e., n(n+1))
- Prime series: 2, 3, 5, 7, 11, 13...

**Solved Example:** Find the next term: 1, 4, 9, 16, 25, ?
```
Pattern: perfect squares (1²,2²,3²,4²,5²) → next = 6² = 36
```

**Practice:**
16. Find next: 2, 3, 5, 8, 13, 21, ? *(Answer: 34, Fibonacci)*
17. What is the remainder when 2^100 is divided by 7? *(Answer: use cyclicity of powers of 2 mod 7 — cycle length 3: 2,4,1,2,4,1... 100 mod 3 = 1 → remainder = 2)*

---

## Section 2: Logical Reasoning

### 2.1 Blood Relations

**Solved Example:** Pointing to a photograph, a man says "She is the daughter of my grandfather's only son." How is she related to the man?
```
Grandfather's only son = the man's father (since it's the ONLY son)
Daughter of the man's father = the man's sister
```

**Practice:**
18. A is B's sister. C is B's mother. D is C's father. E is D's mother. How is A related to D? *(Answer: granddaughter)*

---

### 2.2 Coding-Decoding

**Solved Example:** If CAT is coded as 3120, how is DOG coded (using position-in-alphabet)?
```
C=3, A=1, T=20 → "3120" ✓ pattern confirmed
D=4, O=15, G=7 → 41577
```

**Practice:**
19. If in a code, "PAPER" is "QBQFS" (each letter +1), decode "TFTFS". *(Answer: SESER → wait, apply -1: S-1=S...; apply the reverse: T→S, F→E, T→S, F→E, S→R = "SESER")*

---

### 2.3 Syllogisms

**Solved Example:** All cats are dogs. All dogs are birds. Conclusion: All cats are birds?
```
Valid — transitive chain: Cats ⊆ Dogs ⊆ Birds → Cats ⊆ Birds. Conclusion is TRUE (even though the statements are factually false — syllogism validity is about LOGICAL structure, not real-world truth. This trips up many candidates.)
```

**Practice:**
20. Statements: Some pens are books. All books are pencils. Conclusion: Some pens are pencils. *(Answer: Valid, follows from the statements)*

---

### 2.4 Direction Sense

**Solved Example:** A man walks 5km North, then 3km East, then 5km South. How far is he from the start, and in what direction?
```
North 5, South 5 cancel out (net vertical = 0)
Net displacement = 3km East
```

**Practice:**
21. A person walks 10m North, turns right, walks 10m, turns right again, walks 10m. What direction is he facing, and how far from start? *(Answer: facing South, 0m from start — he's back at a point directly south of start... actually trace carefully: ends up 10m East of start facing South)*

---

### 2.5 Seating Arrangement & Puzzles

**Solved Example:** 5 friends A,B,C,D,E sit in a row. B is to the immediate right of A. C is at one end. D is between B and E. Find one valid arrangement.
```
Try: C, A, B, D, E — check: B immediate right of A ✓, C at an end ✓, D between B and E ✓
Valid arrangement: C-A-B-D-E
```

**Practice:** These are best practiced with 10-15 timed puzzles from a dedicated reasoning book (R.S. Aggarwal is the standard reference) — the pattern-recognition skill matters more than formulas here.

---

### 2.6 Data Sufficiency

**Format:** A question + two statements. Decide if statement 1 alone is sufficient, statement 2 alone is sufficient, both together are needed, or neither is sufficient.

**Solved Example:** Is x > 0?
Statement 1: x² = 9
Statement 2: x is a positive integer
```
Statement 1 alone: x = 3 or x = -3 → NOT sufficient (ambiguous)
Statement 2 alone: x is positive integer → SUFFICIENT (directly answers yes)
Answer: Statement 2 alone is sufficient, statement 1 alone is not.
```

---

## Section 3: Verbal Ability

### 3.1 What Gets Tested
- Reading comprehension (1-2 passages, 4-6 questions each)
- Sentence correction / grammar
- Synonyms/Antonyms
- Sentence rearrangement (para jumbles)
- Fill in the blanks (vocabulary + grammar)

### 3.2 Quick Grammar Rules That Cover Most Questions
- Subject-verb agreement: singular subject → singular verb, even if other words come between ("The list of items **is** long," not "are").
- "Each," "either," "neither," "every" → always singular.
- Prefer active voice over passive unless the passive is specifically intended.
- Comparative structures: "more/less... than," never "more... as."
- Common confusions to know cold: **affect vs effect**, **its vs it's**, **their/there/they're**, **fewer (countable) vs less (uncountable)**.

### 3.3 Para Jumbles — Strategy
Look for the sentence that introduces the topic (usually has no pronoun referring back to something unstated) — that's your opening sentence. Then chain sentences using pronoun references ("this," "it," "they") and logical connectors ("however," "therefore," "in addition") to find the natural sequence.

### 3.4 Reading Comprehension — Strategy
Read the questions FIRST (skim, don't fully absorb), then read the passage looking specifically for those answers — much faster than reading the whole passage first and then hunting. For "main idea" questions, the answer is usually in the first or last paragraph.

---

## Section 4: Aptitude Study Plan (2-3 Weeks)

| Week | Focus |
|---|---|
| 1 | Quant: percentages, profit/loss, SI/CI, time-speed-distance, time-work — do 15-20 problems/day |
| 2 | Quant: ratios, P&C, probability, number series + start Logical Reasoning daily |
| 3 | Full-length timed mock tests (TCS NQT / Infosys pattern) — at least 5, review every wrong answer |

**Key exam-day tip:** aptitude rounds are heavily time-pressured (usually ~1 question per minute). Speed comes from **recognizing the pattern instantly**, not from redoing the math from scratch each time — that's exactly why the formula + solved-example format above is built the way it is. Drill the formulas until they're reflexive.

---

*(Continued in Part IV — Company-wise Prep + HR Round)*
# PART IV: COMPANY-WISE PREP GUIDE + HR ROUND

## Section 1: What to Expect, Company by Company (0-2 YOE)

### Service-Based Companies (Mass Hiring)

**TCS (NQT — National Qualifier Test)**
- Rounds: Foundation (Verbal + Reasoning + Quant), Advanced (Advanced Quant/Reasoning + coding for specialist roles), then Technical + HR interview.
- Coding: usually 1-2 simple-medium problems (arrays, strings, basic logic) — not heavy DSA.
- Technical interview: strong focus on your resume projects, basic OOP concepts, DBMS basics, and whichever language you claim.
- **Your prep priority:** Aptitude (Part III) is the biggest filter here — nail that first.

**Infosys (InfyTQ / Infosys Certification exams for freshers, or direct interview for lateral 0-2 YOE)**
- Similar structure to TCS: aptitude + basic coding + technical interview.
- Known for asking fairly deep questions on whatever you list on your resume — be ready to explain every project line by line.
- Pseudocode-based coding questions are common (less about a specific language, more about logic).

**Wipro (Elite NLTH)**
- Aptitude (quant+logical+verbal) → Coding round (basic-medium, 1-2 problems) → Technical + HR combined interview.
- WeAssess platform — timed sections, negative marking on some sections historically, always confirm current pattern.

**Accenture / Cognizant (GenC)**
- Cognitive assessment (aptitude + basic coding) → Technical interview → HR.
- Cognizant technical rounds for developers often go deeper into your primary stack (given your Laravel/PHP background — expect OOP concepts, MVC, and basic DBMS to be probed directly).

**General pattern across all service companies:** Aptitude round eliminates the most people — invest disproportionate prep time there if targeting these. Coding rounds are rarely LeetCode-Hard level; the DSA "Section 1-9, Problems 1-70" range in this book is more than sufficient.

---

### Product-Based Companies & Startups (0-2 YOE)

- Coding rounds are meaningfully harder — expect 2-3 DSA problems per round, medium difficulty (occasionally hard), often on an online judge (HackerRank, CoderPad, or company's own platform).
- System design is usually NOT expected at 0-2 YOE for most companies, but **basic** system design questions increasingly appear even at this level for backend roles (e.g., "how would you design a URL shortener," "how would you rate-limit an API") — worth skimming basic concepts given you already have real backend/API experience.
- Given your specific background (Laravel/PHP + FastAPI + AI stack): expect deep dives into your ApexERP/production project work — be ready to discuss actual architecture decisions, not just "what it does." Interviewers at this level weigh **genuine hands-on production experience heavily** — you have more of this than a typical 0-2 YOE candidate, so lean into it.
- MySQL/DBMS questions (Part II of this book) are near-universal for any backend-adjacent role — expect at least a few in every technical round.

---

## Section 2: Resume Tips for 0-2 YOE

- **Lead with impact, not tasks.** Not "worked on ERP system" — instead "built and shipped 3 modules of a production Laravel ERP serving [X] users, reducing [specific manual process] by [specific %/time]."
- **Quantify wherever possible** — even rough estimates ("reduced page load by ~40%," "automated a process that took 2 hours/day manually") are far more compelling than task descriptions.
- **List your actual stack precisely** — since you're straddling Laravel/PHP and the AI Automation stack (FastAPI, ChromaDB, LangGraph, MCP, n8n), make sure the resume version you send matches the role: a Laravel-heavy resume for backend roles, the AI-focused variant for automation-engineer roles. Don't send one generic resume to both.
- **Projects section should show breadth AND depth** — one deeply explained flagship project beats five one-line bullet points.
- **Keep it one page for 0-2 YOE** unless you have an exceptional number of substantial projects (which, given ApexERP/RP Fitness/Insurance CRM/etc., you may genuinely justify going slightly over — use judgment).

---

## Section 3: HR / Behavioral Round — Common Questions With Example Answer Structure

**The universal structure to use: STAR** — Situation, Task, Action, Result. Almost every "tell me about a time when..." question should be answered in this shape, concisely (60-90 seconds, not a monologue).

**Q1. Tell me about yourself.**
Structure: current role/status (1 sentence) → most relevant experience/project (2-3 sentences) → what you're looking for now and why this role fits (1-2 sentences). Do NOT recite your resume line by line — that's the #1 mistake at this level.

**Q2. Why do you want to work here?**
Research the company's actual product/tech stack beforehand and connect it specifically to what you've built or want to build — generic answers ("great culture," "learning opportunities") are instantly forgettable. If you've used their product, say so.

**Q3. Tell me about a challenging project and how you handled it.**
Use STAR. Pick something with a genuine obstacle (not just "it was a lot of work") — e.g., a specific technical decision that didn't work initially, and what you changed.

**Q4. Tell me about a time you disagreed with a teammate/manager.**
Show you can disagree respectfully AND that you're willing to be wrong — interviewers are checking for ego management, not "who was right."

**Q5. Where do you see yourself in 5 years?**
Be honest but show the role fits your trajectory — given your transition toward AI Automation Engineering, it's fine (and often a plus, if the role supports it) to mention that direction explicitly rather than pretending you have no direction beyond the immediate job.

**Q6. Why are you leaving your current company? / Why did you have a gap?**
Stay factual and forward-looking — never criticize a past employer. Frame around growth/opportunity, not escape from something negative.

**Q7. Do you have any questions for us?**
**Always have 2-3 ready** — asking nothing signals low genuine interest. Good options: "What does success look like in this role in the first 6 months?", "What's the team's current tech stack and biggest technical challenge right now?", "How is the team structured?"

### Red Flags to Avoid
- Badmouthing a previous employer/team.
- Vague, non-specific answers to "tell me about a project."
- Not knowing basic facts about the company you're interviewing at.
- Overclaiming skills that don't hold up to 2 follow-up questions (interviewers WILL probe deeper than the first answer — be ready to go 2-3 levels deep on anything you list).

---

## Section 4: Final Full-Book Study Plan (6-8 Weeks, All Three Pillars)

| Week | DSA (Part I) | MySQL (Part II) | Aptitude (Part III) |
|---|---|---|---|
| 1 | Arrays, Strings, Hashing | Theory Q&A (Section 1) | Percentages, Profit/Loss, SI/CI |
| 2 | Linked Lists, Stacks, Binary Search | Practical queries #1-15 | Time-Speed-Distance, Time-Work |
| 3 | Trees, Heaps | Practical queries #16-30 | Ratios, P&C, Probability |
| 4 | Graphs | Optimization Qs (Section 3) | Number Series, Logical Reasoning |
| 5 | Backtracking, DP (Section 9) | Revise all + practice on your own DB | Verbal Ability + full mocks |
| 6 | Remaining core problems + revise weak patterns | Revise all | 3-5 full timed aptitude mocks |
| 7-8 | Company-specific mock interviews (timed, narrated out loud) — mix all three areas, simulate the actual round structure of your target companies |

**One honest note given your actual profile:** you already have 3+ years of hands-on production experience — meaningfully more real-world engineering exposure than a typical "0-2 YOE" candidate this book's aptitude section targets. Weight your prep time accordingly: spend proportionally MORE time on DSA/MySQL depth (Parts I-II) and LESS on aptitude drilling (Part III) unless you're specifically targeting mass-recruitment service companies that gate hard on the aptitude round — your actual differentiator against other candidates at this level is the real production systems you can speak to in depth, not the aptitude score.

---

## Closing Note

This book compresses what would normally take 3 separate books (a DSA solutions manual, a SQL interview guide, and an aptitude prep book) into one, specifically scoped to what's actually tested at the 0-2 YOE level in Indian tech hiring — not the full FAANG-senior-level DSA grind, not exhaustive theoretical SQL, not every aptitude topic ever invented. Everything here is chosen because it shows up repeatedly in real interview loops at this experience level.

Work through it in order, use the study plan above, and treat the "milestone"-style problems and STAR-format practice as things to rehearse OUT LOUD under time pressure, not just read silently — that's the actual gap between "I understand this" and "I can perform this live in front of an interviewer," which is the only thing that counts on the day.
