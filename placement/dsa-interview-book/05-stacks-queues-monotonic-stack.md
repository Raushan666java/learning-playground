## Chapter 4: Stacks & Queues (Including Monotonic Stack)

### 4.1 Theory

Stacks solve "matching/nesting" (parentheses), "undo last operation," and — the highest-value interview pattern — **monotonic stack** problems: "next greater/smaller element," histogram-area problems, and daily-temperature-style problems. Queues (specifically `collections.deque`) power BFS and the **monotonic deque** pattern for sliding window max/min.

**Company signal:** Monotonic stack problems (Daily Temperatures, Largest Rectangle in Histogram) are a favorite at Amazon and Google — recognize the pattern instantly, it's a huge time-saver.

### 4.1.1 Stack: LIFO (Last In, First Out)

A stack is a last-in, first-out collection. Think of a stack of plates: the last plate placed is the first removed.

**Core operations and Python implementations:**
- `append(x)` — push onto the top (O(1))
- `pop()` — remove and return the top (O(1))
- `s[-1]` / `peek` — look at the top without removing (O(1))
- `len(s) == 0` — empty check

**Interview signals for "reach for a stack":**
- **Matching / nesting** — parentheses, brackets, HTML tags: push openers, pop on closers
- **"Undo" operations** — browser back button, editor undo, expression undo
- **Evaluating expressions** — postfix/RPN, and the parts of infix
- **Monotonic problems** — "next greater/smaller element" (see 4.1.4)

### 4.1.2 Queue: FIFO (First In, First Out)

A queue is first-in, first-out — like a ticket line. Used for **level-order/tiered processing** where order matters.

**Python: use `collections.deque`, not `list.pop(0)`:**
- `append(x)` — enqueue at the right (O(1))
- `popleft()` — dequeue from the left, O(1)
- `appendleft(x)` — push at the left (O(1))
- `pop()` — remove from the right (O(1))

Using `list.pop(0)` is O(n) and will fail large test cases — always `deque`.

### 4.1.3 Deque (Double-Ended Queue)

`collections.deque` gives O(1) push/pop at BOTH ends. This powers:
- The **monotonic deque** for sliding window max/min
- BFS queues (plus fast appendleft)
- Any "look at both ends" problem

### 4.1.4 Monotonic Stack — the High-Value Pattern

A **monotonic stack** keeps its elements in sorted order (increasing or decreasing) from bottom to top. It's the tool for "next greater/smaller element" style problems.

**Why it works:** when you push an element, you first pop all elements it "dominates." Those popped elements have just found their "answer" (the new element is the next greater/smaller). Elements never get their answer twice → total work is O(n) even though it looks nested.

**Two flavors:**
- **Monotonic decreasing stack** (values decrease bottom→top, i.e., new values pop smaller ones) → for "next greater element." The stack holds candidates for "greater" answers; a big value pops everyone smaller.
- **Monotonic increasing stack** → for "next smaller element" and histogram area.

**Recognizing it:** the phrase "next greater/smaller element," "number opposite a larger value," "stock span," "area of rectangle with histogram," or any "for each element, look to the left/right for the nearest greater/smaller." If you'd naturally want to "look behind as you scan forward," it's a monotonic stack.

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

# Basic stack template (matching/nesting)
def stack_match(items, openers, closers_map):
    stack = []
    for item in items:
        if item in openers:
            stack.append(item)          # push openers
        elif stack and closers_map[item] == stack[-1]:
            stack.pop()                 # matching closer pops
        else:
            return False                # mismatched/bare closer
    return not stack                    # no unclosed openers left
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
Time O(n), Space O(n). **Pattern:** push openers, on a closer check the top matches and pop. `return not stack` catches leftover unclosed openers like `"((("`. The dict maps each closer to its required opener.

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
Time O(n), Space O(n). **Pattern:** monotonic decreasing stack — each time a warmer day arrives, it "settles" (pops) every ancestor day still waiting for a warmer forecast, recording the distance. Elements are pushed/popped exactly once → O(n) despite the while loop.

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
Time O(n), Space O(n). **Pattern:** monotonic increasing stack — when we hit a shorter bar, calculate the max rectangle using the just-popped bar as the height, extending left/right to the current boundaries. The `[0]` sentinel guarantees the stack gets fully flushed at the end. Hard, but high value — Amazon/Google staple.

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
All ops O(1) time, O(n) space. **Pattern:** helper `min_stack` tracking the running minimum at each level — the top of `min_stack` is always the current minimum. Both stacks push/pop in lockstep so the min is always consistent. A space-optimized variant stores deltas, but this clean version is what interviewers expect.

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
Time O(n), Space O(k). **Pattern:** monotonic decreasing deque — front is always the current window max. Pop from the back anything smaller than the new element (they can never be a max while the new element is in the window), then pop from the front anything that fell out of the window. Each element pushed/popped once → O(n).

---

**Problem 63: Evaluate Reverse Polish Notation (Postfix)**
```python
def eval_rpn(tokens):
    stack = []
    operators = {'+', '-', '*', '/'}
    for t in tokens:
        if t in operators:
            b = stack.pop()
            a = stack.pop()
            if t == '+': stack.append(a + b)
            elif t == '-': stack.append(a - b)
            elif t == '*': stack.append(a * b)
            else: stack.append(int(a / b))  # truncate toward zero
        else:
            stack.append(int(t))
    return stack[0]
```
Time O(n), Space O(n). **Pattern:** push operands; on an operator pop two, compute, push the result. Postfix has no parentheses ambiguity — order is fully determined. The `int(a / b)` gives C-style truncation toward zero (careful: `//` truncates toward negative infinity, which is WRONG here for negative operands).

---

**Problem 64: Next Greater Element**
```python
def next_greater_element(nums1, nums2):
    next_gt = {}
    stack = []
    for n in nums2:
        while stack and stack[-1] < n:
            next_gt[stack.pop()] = n
        stack.append(n)
    return [next_gt.get(n, -1) for n in nums1]
```
Time O(n + m), Space O(n). **Pattern:** monotonic stack over nums2 to precompute each element's next greater into a map, then answer nums1 by lookup. This is the canonical "next greater" and directly generalizes Problem 59 with a value map. Circular variants iterate twice with `mod n`.

---

**Problem 65: Implement Queue using Stacks**
```python
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        self._shift()
        return self.out_stack.pop()

    def peek(self):
        self._shift()
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack

    def _shift(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
```
Amortized O(1) per operation, O(n) space. **Pattern:** two stacks — `in_stack` for pushes, `out_stack` for pops; transferring reverses order so the oldest element is on top of `out_stack`. Amortized O(1) because each element is moved at most once between stacks. The `_shift` only runs when out_stack is empty.

---

**Problem 66: Decode String** (e.g. "3[a2[c]]" → "accaccacc")
```python
def decode_string(s):
    stack = []
    curr_str = ''
    curr_num = 0
    for ch in s:
        if ch.isdigit():
            curr_num = curr_num * 10 + int(ch)
        elif ch == '[':
            stack.append((curr_str, curr_num))
            curr_str, curr_num = '', 0
        elif ch == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
        else:
            curr_str += ch
    return curr_str
```
Time O(n·max repeat), Space O(depth). **Pattern:** stack of `(prev_string, repeat_count)` frames saves the state before each `[`, and on `]` pops and multiplies. Multi-digit numbers are accumulated via `curr_num * 10 + int(ch)`. The key is that `curr_str`/`curr_num` are the "working" buffers inside the current bracket level.

---

### 4.4 Edge Cases & Pitfalls

**Edge cases to always check:**
- **Empty stack** — calling `.pop()` or `.top()` on empty raises IndexError; guard with `if not stack` first (every monotonic template checks this).
- **Bare closer** — `")"` in Valid Parentheses: stack is empty when a closer arrives → must return False, not crash.
- **Single bracket / single element** — e.g., `"("` → `not stack` is False.
- **Histogram with one bar** — sentinel `[0]` must still produce the area = height[0]*1.
- **Sliding window k = length of array** — one window; k = 1 — every element is a max.
- **RPN negative division** — use `int(a/b)` for truncation toward zero, not `//`.
- **Number 0 as operand** — isdigit() on `'0'` is True; don't treat it as not-a-number.
- **Multi-digit and repeated numbers in Decode String** — `curr_num*10` accumulates correctly.

**Common pitfalls:**
- **Forgetting the guard `stack and`** in monotonic while loops — you'll IndexError on the first pop.
- **Using `list.pop(0)` for a queue** — O(n) per pop, kills performance; use `deque.popleft()`.
- **Comparing values vs indices in monotonic stacks** — decide whether you store indices (needed for distance like Daily Temperatures) or values (needed to look up). Mixing them is the classic bug.
- **Wrong truncation for negative division** in RPN — `-3 // 2 = -2` (floor) but the problem wants `-1` (toward zero); use `int(-3/2)`.
- **Not resetting working buffers after `[` in Decode String** — you must reset `curr_str` and `curr_num` after pushing the frame, or the next level doubles content.
- **Valid Parentheses: returning True immediately on a matched pair** — must scan the WHOLE string (e.g., `"([{}])"` needs full scan; a bare `"()[]"` mismatch between types is caught only by stack-top comparison).

### 4.5 Mock Drill

**Mock interview sequence (aim 6-10 min each):**
1. Valid Parentheses → then extend to "longest valid parentheses" (stack of indices)
2. Daily Temperatures → Next Greater Element (the map version)
3. Sliding Window Maximum (monotonic deque)
4. Build Min Stack from scratch and justify O(1) min

**Mock interview questions to answer out loud:**
- "How is a monotonic stack O(n) when the while loop seems nested?" — each element is pushed once and popped once, so total pops ≤ n.
- "When do you store indices vs values in a monotonic stack?" — indices when you need distance or position (Daily Temperatures, Largest Rectangle); values when you only need the element (Next Greater).
- "Why use a deque for sliding window max instead of a heap?" — both give the max, but the deque also drops out-of-window elements from the FRONT in O(1); a heap would need lazy deletion.
- "Explain the two-stack queue and its amortized cost" — each element enters in_stack once and is transferred to out_stack at most once → amortized O(1).

**Self-test tip:** before submitting any monotonic stack, run a small "strictly increasing" and "strictly decreasing" input mentally to confirm the stack behaves monotonically.

### 4.6 Chapter Quiz

**1. Which data structure should you use for a FIFO queue in Python performance-sensitive code?**
(a) list
(b) collections.deque
(c) set
(d) tuple

**Answer: b**

**2. A monotonic stack's total time is O(n) because:**
(a) It uses a balanced tree
(b) Each element is pushed and popped at most once
(c) It sorts the input
(d) It uses O(1) space

**Answer: b**

**3. In Evaluate RPN, how do you truncate division toward zero for negatives?**
(a) `a // b`
(b) `int(a / b)`
(c) `abs(a // b)`
(d) `floor(a / b)`

**Answer: b**

**4. What does `while stack and temps[stack[-1]] < t` accomplish in Daily Temperatures?**
(a) It sorts the temperatures
(b) It pops cooler days waiting for a warmer forecast and records their distance
(c) It removes duplicates
(d) It computes the average

**Answer: b**

**5. For Sliding Window Maximum, when should you pop from the FRONT of the deque?**
(a) When a larger value arrives
(b) When the front index falls outside the current window (index <= i - k)
(c) When the window is empty
(d) Never — only pop from the back

**Answer: b**

### 4.7 Exercises

1. Implement Valid Parentheses that also returns the index of the first mismatched bracket, or -1 if valid.

2. Solve "Car Fleet" (monotonic stack of arrival times sorted by position) and "Asteroid Collision" (stack with sign/magnitude comparison).

3. Implement "Online Stock Span" with a monotonic stack storing (price, span).

4. For Sliding Window Maximum, write a brute O(n·k) version and the O(n) monotonic deque; compare on a large array.

5. Implement "Basic Calculator II" (with + - * / precedence) using a stack that handles operators by pushing and combining.

6. Solve "Longest Valid Parentheses" using a stack of indices — a genuinely hard extension of Valid Parentheses.

### 4.8 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

- **Evaluate Reverse Polish Notation** — stack, pop two on operator (Full Solution 63 above)
- **Next Greater Element II (circular array)** — monotonic stack, iterate array twice (mod n)
- **Implement Queue using Stacks** — two stacks, transfer on pop/peek (Full Solution 65 above)
- **Basic Calculator II** — stack for handling +,-,*,/ precedence
- **Asteroid Collision** — stack, compare signs and magnitudes on push
- **Car Fleet** — sort by position, monotonic stack of arrival times
- **Online Stock Span** — monotonic stack storing (price, span)
- **Basic Calculator I** — stack of tokens + sign handling for ( )
- **Trapping Rain Water (stack version)** — monotonic decreasing stack of indices, accumulate width × bounded height (Chapter 1 Problem 5 gives the O(1)-space two-pointer alternative)

### 4.9 Summary

- Stacks power matching, "undo," and expression evaluation; queues (via `deque`) power FIFO/BFS; the deque adds O(1) both-ends access.
- The **monotonic stack/deque** is the standout interview pattern — recognize "next greater/smaller," "histogram area," and "sliding window max/min," and reach for it.
- Store **indices** when you need position/distance; store **values** when you only need the element.
- Always guard against empty-stack access; use `deque` not `list.pop(0)`; truncate RPN division toward zero with `int(a/b)`.
- Know how to justify O(n) monotonic complexity: each element is pushed/popped at most once, so even a nested-looking while loop is total O(n).

**Practical Takeaways:**
1. When you see "next greater/smaller element," immediately think monotonic stack — it's ~always the answer.
2. When you see "sliding window max/min," think monotonic deque, not a heap.
3. For expression evaluation, keep the working buffers (current number / current string) separate from stack frames.
4. Practice the top-3 monsters (Histogram, Daily Temperatures, Sliding Window Max) from memory — they recur constantly.

### 4.10 Exercises (Advanced)

1. Combine Daily Temperatures + Next Greater Element II: solve "next greater element in a circular array" — the double-pass with `mod n` captures wrap-around.

2. Implement a **Min Stack in O(1) space** using a delta-tracking trick (store `2*val - prev_min` and recover the min on pop). Compare to the two-stack version.

3. Solve "132 Pattern" — a monotonic stack hard problem that locates indices i < j < k with nums[i] < nums[k] < nums[j].

4. For the deque sliding-window minimum (not max), flip the comparison operators and confirm correctness.

5. Write an infix-to-postfix converter using the standard shunting-yard stack, then reuse `eval_rpn` to evaluate it.

