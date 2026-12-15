# Coding Interview Q&A (60 Questions)

---

## Arrays (10 Questions)

### Q1: Two Sum
**Answer:**
- Hash map approach: store each `value -> index` as you scan; for every number check whether `target - value` is already in the map.
- One pass is enough because the complement must have appeared earlier in the array.
**Time:** O(n) single pass; O(n) if the hash map degenerates to O(n²) per lookup in theory.
**Space:** O(n) for the map.

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [seen[diff], i]
        seen[n] = i
    return []
```

### Q2: Best Time to Buy and Sell Stock
**Answer:**
- Track the cheapest price seen so far; the profit at any day is current price minus that minimum.
- Greedy: one scan, update the minimum buy price, and keep the best profit seen.
**Time:** O(n).
**Space:** O(1).

```python
def max_profit(prices):
    buy = prices[0]
    profit = 0
    for price in prices[1:]:
        if price < buy:
            buy = price
        profit = max(profit, price - buy)
    return profit
```

### Q3: Product of Array Except Self
**Answer:**
- Do not use division; compute prefix products left-to-right, then multiply suffix products right-to-left.
- First pass writes the running left product into the output; second pass multiplies by the running right product.
**Time:** O(n) two passes.
**Space:** O(1) extra (output array does not count).

```python
def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
```

### Q4: Merge Intervals
**Answer:**
- Sort intervals by start time so overlaps become adjacent.
- If the current interval starts after the last merged end, push a new interval; otherwise extend the last end to the max.
**Time:** O(n log n) dominated by the sort.
**Space:** O(n) for the merged result.

```python
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    out = []
    for lo, hi in intervals:
        if not out or lo > out[-1][1]:
            out.append([lo, hi])
        else:
            out[-1][1] = max(out[-1][1], hi)
    return out
```

### Q5: Rotate Array
**Answer:**
- Rotate right by k using three reversals: reverse all, reverse first k, reverse the rest.
- Reduce k modulo n first so k always fits the array size.
**Time:** O(n) each element is touched a constant number of times.
**Space:** O(1).

```python
def rotate(nums, k):
    n = len(nums)
    k %= n
    reverse(nums, 0, n - 1)
    reverse(nums, 0, k - 1)
    reverse(nums, k, n - 1)

def reverse(nums, i, j):
    while i < j:
        nums[i], nums[j] = nums[j], nums[i]
        i += 1
        j -= 1
```

### Q6: Subarray Sum Equals K
**Answer:**
- Use prefix sums with a hash map counting how many times each prefix sum has occurred.
- For each index, the number of subarrays ending here equals the count of `(running_sum - k)` seen before.
**Time:** O(n).
**Space:** O(n) for the prefix frequency map.

```python
def subarray_sum(nums, k):
    prefix = {0: 1}
    total = 0
    count = 0
    for n in nums:
        total += n
        count += prefix.get(total - k, 0)
        prefix[total] = prefix.get(total, 0) + 1
    return count
```

### Q7: Contains Duplicate
**Answer:**
- Insert every element into a set; the moment an insert fails, a duplicate exists.
- The set gives O(1) average lookup, turning the O(n²) pair scan into O(n).
**Time:** O(n).
**Space:** O(n).

```python
def contains_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
```

### Q8: Container With Most Water
**Answer:**
- Two pointers at both ends; the area is width times the smaller height.
- Move the pointer at the smaller height inward, because only a taller wall can improve the area.
**Time:** O(n) single scan.
**Space:** O(1).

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
```

### Q9: Maximum Product Subarray
**Answer:**
- A negative times a negative can become the maximum, so track both current max and current min product.
- At each element, recompute both from the previous max and min; keep the global best.
**Time:** O(n).
**Space:** O(1).

```python
def max_product(nums):
    best = cur_max = cur_min = nums[0]
    for n in nums[1:]:
        cur_max, cur_min = max(n, cur_max * n, cur_min * n), min(n, cur_max * n, cur_min * n)
        best = max(best, cur_max)
    return best
```

### Q10: Move Zeroes
**Answer:**
- Maintain a write pointer; every non-zero element is swapped/placed forward, leaving zeroes at the tail.
- One pass preserves relative order of the non-zero elements.
**Time:** O(n).
**Space:** O(1), in-place.

```python
def move_zeroes(nums):
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1
    return nums
```

---

## Strings (10 Questions)

### Q11: Valid Anagram
**Answer:**
- Count character frequencies of both strings; they are anagrams if the counts match.
- A manual dictionary keeps it interview-friendly instead of relying on the Counter shortcut.
**Time:** O(n) where n is the string length.
**Space:** O(1) for lowercase letters (bounded character set).

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for ch in t:
        if count.get(ch, 0) == 0:
            return False
        count[ch] -= 1
    return True
```

### Q12: Longest Palindromic Substring
**Answer:**
- Expand around every center, including both odd (i, i) and even (i, i+1) centers.
- Keep the longest valid window found; expanding two pointers outward gives all palindromes.
**Time:** O(n²), each center expands at most n times.
**Space:** O(1) extra (answer slice is O(1) via indices).

```python
def longest_palindrome(s):
    res = ""
    for i in range(len(s)):
        for lo, hi in ((i, i), (i, i + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            if hi - lo - 1 > len(res):
                res = s[lo + 1:hi]
    return res
```

### Q13: Valid Parentheses
**Answer:**
- Push every opening bracket; pop on a closing bracket and verify it matches the top of the stack.
- The stack must be empty at the end, or unmatched openers remain.
**Time:** O(n).
**Space:** O(n) worst case.

```python
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

### Q14: Reverse Words in a String
**Answer:**
- Skip spaces, collect words, then join them in reversed order.
- A manual scan avoids relying on split/filter magic and handles multiple spaces.
**Time:** O(n).
**Space:** O(n) for the word list.

```python
def reverse_words(s):
    words = []
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] == " ":
            i += 1
        j = i
        while j < n and s[j] != " ":
            j += 1
        if i < j:
            words.append(s[i:j])
        i = j
    return " ".join(reversed(words))
```

### Q15: Longest Substring Without Repeating Characters
**Answer:**
- Sliding window with the last-seen index of each character.
- When a repeat occurs inside the window, jump the left edge past that earlier occurrence.
**Time:** O(n), each character is seen a constant number of times.
**Space:** O(1) bounded by the character set.

```python
def length_of_longest_substring(s):
    seen = {}
    start = 0
    best = 0
    for i, ch in enumerate(s):
        if ch in seen and seen[ch] >= start:
            start = seen[ch] + 1
        seen[ch] = i
        best = max(best, i - start + 1)
    return best
```

### Q16: Group Anagrams
**Answer:**
- The sorted string is the canonical key; every anagram maps to the same key.
- Use a defaultdict of lists and append each word under its sorted key.
**Time:** O(n \* k log k), k is the average word length and sorting builds the key.
**Space:** O(n \* k) for the grouped output.

```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        key = tuple(sorted(w))
        groups[key].append(w)
    return list(groups.values())
```

### Q17: Longest Common Prefix
**Answer:**
- Start with the first word as the prefix, then shrink it against every following word.
- Shrinking is safe because a common prefix can only get shorter as more words are considered.
**Time:** O(S) where S is the sum of all characters compared.
**Space:** O(1) extra.

```python
def longest_common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for w in words[1:]:
        while not w.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix
```

### Q18: Valid Palindrome
**Answer:**
- Two pointers from both ends, skipping anything that is not alphanumeric.
- Compare the cleaned characters case-insensitively; any mismatch returns False.
**Time:** O(n).
**Space:** O(1).

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```

### Q19: First Unique Character
**Answer:**
- Count frequencies in one pass, then scan again to find the first index with count 1.
- A Counter gives O(1) average lookups per character.
**Time:** O(n) two linear passes.
**Space:** O(1) for lowercase.

```python
from collections import Counter

def first_unique(s):
    count = Counter(s)
    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i
    return -1
```

### Q20: String to Integer (atoi)
**Answer:**
- Strip whitespace, parse one sign, then accumulate digits with overflow clamping to the 32-bit range.
- Stop at the first non-digit character and ignore everything after it.
**Time:** O(n).
**Space:** O(1).

```python
def my_atoi(s):
    s = s.strip()
    if not s:
        return 0
    sign = -1 if s[0] == "-" else 1
    if s[0] in "+-":
        s = s[1:]
    result = 0
    for ch in s:
        if not ch.isdigit():
            break
        result = result * 10 + int(ch)
    result *= sign
    return max(-2**31, min(result, 2**31 - 1))
```

---

## Linked Lists (8 Questions)

### Q21: Reverse Linked List
**Answer:**
- Walk three pointers: prev, current, and next; flip each current.next to point backward.
- prev ends up as the new head when current reaches null.
**Time:** O(n).
**Space:** O(1), iterative.

```python
def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
```

### Q22: Detect Cycle in Linked List
**Answer:**
- Floyd's tortoise and hare: slow moves one step, fast moves two.
- If they ever meet while fast still has nodes to advance, a cycle exists.
**Time:** O(n).
**Space:** O(1).

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

### Q23: Merge Two Sorted Lists
**Answer:**
- Dummy-head pattern: compare heads and append the smaller node to the merged tail.
- When one list is exhausted, append the remaining list whole.
**Time:** O(n + m).
**Space:** O(1) beyond the dummy node.

```python
def merge_two(l1, l2):
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```

### Q24: Middle of the Linked List
**Answer:**
- Slow and fast pointers; fast moves twice per iteration.
- When fast hits the end, slow is exactly at the middle.
**Time:** O(n).
**Space:** O(1).

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### Q25: Remove Nth Node From End
**Answer:**
- Advance the fast pointer by n steps first, then move both pointers together.
- The slow pointer lands just before the target node; rewire its next to skip the node.
**Time:** O(L) one pass.
**Space:** O(1).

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

### Q26: LRU Cache
**Answer:**
- An OrderedDict gives O(1) get/move_to_end/put/popitem, which is exactly the LRU semantics.
- On access, move the key to the end; on full capacity, evict the least recently used first item.
**Time:** O(1) for both get and put.
**Space:** O(capacity).

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)
```

### Q27: Intersection of Two Linked Lists
**Answer:**
- Two pointers traverse both lists; when one reaches the end, it switches to the other list's head.
- After at most two passes, the pointers meet at the intersection or both reach null.
**Time:** O(n + m).
**Space:** O(1).

```python
def get_intersection(head_a, head_b):
    a, b = head_a, head_b
    while a is not b:
        a = a.next if a else head_b
        b = b.next if b else head_a
    return a
```

### Q28: Add Two Numbers
**Answer:**
- Add digit by digit with a running carry, like manual addition from the least significant digit.
- Both lists are already reversed, so iterate head to tail while either list or the carry remains.
**Time:** O(max(n, m)).
**Space:** O(1) beyond the output list.

```python
def add_two_numbers(l1, l2):
    dummy = cur = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
        carry = total // 10
        cur.next = ListNode(total % 10)
        cur = cur.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next
```

---

## Trees (8 Questions)

### Q29: Maximum Depth of Binary Tree
**Answer:**
- The depth of a null node is 0; otherwise it is 1 plus the max of the children's depths.
- Classic recursive divide-and-conquer.
**Time:** O(n) each node visited once.
**Space:** O(h) recursion stack, h is the tree height.

```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### Q30: Invert Binary Tree
**Answer:**
- Swap the children, then invert each child subtree recursively.
- The swap must happen using both recursive calls on the original children.
**Time:** O(n).
**Space:** O(h).

```python
def invert_tree(root):
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```

### Q31: Binary Tree Level Order Traversal
**Answer:**
- BFS with a queue; process the current level's size first so each layer becomes one list.
- Enqueue children as you pop, keeping the level boundaries clean.
**Time:** O(n).
**Space:** O(n) for the queue in the worst case.

```python
from collections import deque

def level_order(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res
```

### Q32: Validate Binary Search Tree
**Answer:**
- Pass a (low, high) bound window down the recursion; each node must satisfy low < val < high.
- Any violation returns False, including silently equal duplicates.
**Time:** O(n).
**Space:** O(h).

```python
def is_valid_bst(root):
    def check(node, lo, hi):
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return check(node.left, lo, node.val) and check(node.right, node.val, hi)
    return check(root, float("-inf"), float("inf"))
```

### Q33: Lowest Common Ancestor of a BST
**Answer:**
- If both keys are smaller, the LCA is in the left subtree; if both larger, in the right.
- The first node where the keys split, or one equals the current, is the LCA.
**Time:** O(h).
**Space:** O(1), iterative.

```python
def lowest_common_ancestor(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
```

### Q34: Diameter of Binary Tree
**Answer:**
- The diameter is the longest path between any two nodes, tracked as the max of left_depth + right_depth.
- Depth recursion returns height while updating the global best at every node.
**Time:** O(n).
**Space:** O(h).

```python
def diameter(root):
    best = 0

    def depth(node):
        nonlocal best
        if not node:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best
```

### Q35: Symmetric Tree
**Answer:**
- Check that the left subtree mirrors the right: left-of-a compares to right-of-b at each level.
- Base cases are both null, or one null, or a value mismatch.
**Time:** O(n).
**Space:** O(h).

```python
def is_symmetric(root):
    def mirror(a, b):
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)
    return mirror(root.left, root.right) if root else True
```

### Q36: Kth Smallest Element in a BST
**Answer:**
- In-order traversal of a BST yields sorted order.
- Iterative stack traversal; count down from k and return the value when the counter hits zero.
**Time:** O(h + k).
**Space:** O(h) for the stack.

```python
def kth_smallest(root, k):
    stack, cur = [], root
    while stack or cur:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
```

---

## Stacks & Queues (6 Questions)

### Q37: Min Stack
**Answer:**
- Maintain a parallel stack storing the minimum seen at each level.
- On pop, pop both stacks so the min stack tracks the state exactly.
**Time:** O(1) for every operation.
**Space:** O(n) for two stacks.

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        cur_min = min(val, self.min_stack[-1]) if self.min_stack else val
        self.min_stack.append(cur_min)

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
```

### Q38: Implement Queue Using Stacks
**Answer:**
- Keep an inbox and an outbox; pushes go to inbox, pops drain inbox into outbox only when outbox is empty.
- Drain-on-demand makes the pop amortized O(1).
**Time:** Amortized O(1) per operation.
**Space:** O(n).

```python
class MyQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x):
        self.inbox.append(x)

    def _drain(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self._drain()
        return self.outbox.pop()

    def peek(self):
        self._drain()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox
```

### Q39: Next Greater Element
**Answer:**
- Scan right to left keeping a decreasing stack of candidate greater values.
- Pop everything smaller than the current number; the next greater is what remains on top.
**Time:** O(n), each element pushed and popped once.
**Space:** O(n).

```python
def next_greater(nums):
    res = [-1] * len(nums)
    stack = []
    for i in range(len(nums) - 1, -1, -1):
        while stack and stack[-1] <= nums[i]:
            stack.pop()
        if stack:
            res[i] = stack[-1]
        stack.append(nums[i])
    return res
```

### Q40: Evaluate Reverse Polish Notation
**Answer:**
- Stack machine: push numbers, and for an operator pop two operands, compute, and push the result.
- Use float-then-int division for truncation toward zero on negative numbers.
**Time:** O(n).
**Space:** O(n) for the stack.

```python
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(t))
    return stack[0]
```

### Q41: Remove All Adjacent Duplicates in String
**Answer:**
- Process left to right with a stack; if the top equals the next character, pop instead of push.
- Remaining chars in the stack are the deduplicated string in order.
**Time:** O(n).
**Space:** O(n).

```python
def remove_duplicates(s):
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)
```

### Q42: Daily Temperatures
**Answer:**
- Monotonic decreasing stack of indices; when a warmer day arrives, resolve all colder indices waiting beneath it.
- The resolved answer is the index distance.
**Time:** O(n), each index pushed and popped once.
**Space:** O(n).

```python
def daily_temperatures(temps):
    res = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res
```

---

## Graphs (6 Questions)

### Q43: Number of Islands
**Answer:**
- Scan the grid; on finding a "1" increment the count and flood-fill the whole island to "0".
- Flood-fill via DFS in four directions sinks the island so it is not counted again.
**Time:** O(rows x cols).
**Space:** O(rows x cols) in the worst recursion depth.

```python
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] == "0":
            return
        grid[r][c] = "0"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)
    return count
```

### Q44: Clone Graph
**Answer:**
- Hash map from original node to clone, built lazily by DFS.
- A clone is created on first visit; then all neighbor clones are attached recursively.
**Time:** O(V + E).
**Space:** O(V) for the map and recursion.

```python
def clone_graph(node):
    if not node:
        return None
    clones = {}

    def clone(n):
        if n in clones:
            return clones[n]
        copy = Node(n.val)
        clones[n] = copy
        for neighbor in n.neighbors:
            copy.neighbors.append(clone(neighbor))
        return copy

    return clone(node)
```

### Q45: Course Schedule (Topological Sort)
**Answer:**
- Build the adjacency list and in-degree array; every course with zero prerequisites goes in the queue.
- Kahn's algorithm processes zero in-degree courses; a cycle exists if not all courses are processed.
**Time:** O(V + E).
**Space:** O(V + E) for adjacency.

```python
from collections import deque

def can_finish(num_courses, prerequisites):
    indegree = [0] * num_courses
    adj = [[] for _ in range(num_courses)]
    for a, b in prerequisites:
        adj[b].append(a)
        indegree[a] += 1
    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    done = 0
    while q:
        cur = q.popleft()
        done += 1
        for nxt in adj[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return done == num_courses
```

### Q46: BFS Shortest Path in a Grid
**Answer:**
- BFS from the start because BFS guarantees the shortest path on a uniform-weight grid.
- Mark cells as visited in place by flipping open cells to blocked, storing the distance in the queue entry.
**Time:** O(n²) for an n x n grid.
**Space:** O(n²) for the queue worst case.

```python
from collections import deque

def shortest_path(grid):   # 0 = open, 1 = blocked
    n = len(grid)
    if grid[0][0] == 1:
        return -1
    q = deque([(0, 0, 1)])
    grid[0][0] = 1
    while q:
        r, c, d = q.popleft()
        if (r, c) == (n - 1, n - 1):
            return d
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append((nr, nc, d + 1))
    return -1
```

### Q47: Detect Cycle in a Directed Graph
**Answer:**
- Three-state DFS: unvisited, in-progress, done.
- Encountering a node already in-progress on the current call-stack path means a back edge, hence a cycle.
**Time:** O(V + E).
**Space:** O(V) for state plus recursion.

```python
def has_cycle(num_nodes, edges):
    adj = [[] for _ in range(num_nodes)]
    for a, b in edges:
        adj[a].append(b)
    state = [0] * num_nodes

    def dfs(u):
        if state[u] == 1:
            return True
        if state[u] == 2:
            return False
        state[u] = 1
        for v in adj[u]:
            if dfs(v):
                return True
        state[u] = 2
        return False

    return any(dfs(i) for i in range(num_nodes))
```

### Q48: Number of Provinces
**Answer:**
- A province is one connected component in the friendship matrix.
- Run DFS from every unvisited city, marking all reachable cities visited and counting one province per launch.
**Time:** O(n²) to traverse the matrix.
**Space:** O(n) for the visited array.

```python
def find_circle_num(is_connected):
    n = len(is_connected)
    seen = [False] * n
    count = 0

    def dfs(i):
        seen[i] = True
        for j in range(n):
            if is_connected[i][j] and not seen[j]:
                dfs(j)

    for i in range(n):
        if not seen[i]:
            count += 1
            dfs(i)
    return count
```

---

## Dynamic Programming (8 Questions)

### Q49: Climbing Stairs
**Answer:**
- The ways to reach step i equal the ways to reach i-1 plus the ways to reach i-2 (Fibonacci).
- Rolling two variables avoids the full DP table.
**Time:** O(n).
**Space:** O(1).

```python
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b
```

### Q50: House Robber
**Answer:**
- dp[i] = max(skip this house, rob this house plus dp[i-2]).
- Two rolling variables replace the whole array: prev represents i-2, cur represents i-1.
**Time:** O(n).
**Space:** O(1).

```python
def rob(nums):
    prev, cur = 0, 0
    for n in nums:
        prev, cur = cur, max(cur, prev + n)
    return cur
```

### Q51: Coin Change
**Answer:**
- dp[a] = minimum coins to make amount a; initialize dp[0] = 0 and everything else to infinity.
- For each amount, try every coin and take the minimum of dp[a - coin] + 1.
**Time:** O(amount x coins).
**Space:** O(amount).

```python
def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for amt in range(1, amount + 1):
        for coin in coins:
            if amt - coin >= 0:
                dp[amt] = min(dp[amt], dp[amt - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1
```

### Q52: 0/1 Knapsack
**Answer:**
- Iterate items in the outer loop and capacities backwards so each item is used at most once.
- dp[w] = max(exclude item, include item with remaining capacity w - weight[i]).
**Time:** O(n x capacity).
**Space:** O(capacity), one rolling row.

```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]
```

### Q53: Longest Increasing Subsequence
**Answer:**
- Maintain a tails array of the smallest possible tail for each LIS length.
- Binary search places each number; replacing a tail keeps future growth room open.
**Time:** O(n log n).
**Space:** O(n).

```python
import bisect

def length_of_lis(nums):
    tails = []
    for n in nums:
        i = bisect.bisect_left(tails, n)
        if i == len(tails):
            tails.append(n)
        else:
            tails[i] = n
    return len(tails)
```

### Q54: Edit Distance
**Answer:**
- dp[i][j] = edit distance between word1[:i] and word2[:j] with insert, delete, replace as the three moves.
- Seed the first row and column with the lengths, then fill by the three-way minimum.
**Time:** O(m x n).
**Space:** O(m x n) two-dimensional table.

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
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]
```

### Q55: Maximum Subarray
**Answer:**
- Kadane's algorithm: the best sum ending here is max(current element, current element plus previous best-ending).
- A negative running sum is discarded because adding it only hurts future subarrays.
**Time:** O(n).
**Space:** O(1).

```python
def max_subarray(nums):
    cur = best = nums[0]
    for n in nums[1:]:
        cur = max(n, cur + n)
        best = max(best, cur)
    return best
```

### Q56: Unique Paths
**Answer:**
- dp[r][c] = dp[r-1][c] + dp[r][c-1], since you can only arrive from above or the left.
- A single rolling row updates left-to-right so the previous row's value still exists in place.
**Time:** O(m x n).
**Space:** O(n).

```python
def unique_paths(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[-1]
```

---

## Greedy & Binary Search (4 Questions)

### Q57: Jump Game
**Answer:**
- Greedy: track the furthest index reachable; if the current index ever exceeds it, you are stuck.
- At each position extend reach with i + nums[i] and take the max.
**Time:** O(n).
**Space:** O(1).

```python
def can_jump(nums):
    reach = 0
    for i, n in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + n)
    return reach >= len(nums) - 1
```

### Q58: Task Scheduler
**Answer:**
- The most frequent task dictates the skeleton: it appears max_freq times with a cooling gap of n between copies.
- Formula: idle-frame slots (max_freq - 1) x (n + 1) plus the count of tasks tied at max_freq; floor with total tasks length.
**Time:** O(number of tasks) plus a constant count of frequencies.
**Space:** O(1) given a bounded alphabet.

```python
from collections import Counter

def least_interval(tasks, n):
    counts = Counter(tasks)
    max_freq = max(counts.values())
    num_max = sum(1 for c in counts.values() if c == max_freq)
    return max(len(tasks), (max_freq - 1) * (n + 1) + num_max)
```

### Q59: Search in Rotated Sorted Array
**Answer:**
- Standard binary search, but first decide which half is sorted using the mid element versus the low element.
- If the target lies in the sorted half, search there; otherwise discard it and go to the other half.
**Time:** O(log n).
**Space:** O(1).

```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```

### Q60: Find Peak Element
**Answer:**
- Binary search on the shape: if mid is less than its right neighbor, the peak lies to the right; otherwise go left.
- Each step halves the search space while preserving the guarantee that a peak exists in the chosen window.
**Time:** O(log n).
**Space:** O(1).

```python
def find_peak(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo
```