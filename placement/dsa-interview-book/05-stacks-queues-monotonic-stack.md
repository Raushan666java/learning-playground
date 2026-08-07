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
