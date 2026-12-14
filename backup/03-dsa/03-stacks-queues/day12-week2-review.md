# Day 12 — Week 2 Review + Mock

---

## Learning Objectives
- Review all Week 2 topics
- Solve 5 mixed problems
- Practice under interview pressure

---

## Part 1: Week 2 Review (1 hour)

### Topics Covered
```
Day 8: Linked Lists Basics
Day 9: Linked Lists Advanced
Day 10: Stacks & Queues Basics
Day 11: Stacks & Queues Advanced
```

### Day-by-Day Recap

| Day | Topic | Core Concept | Key Technique | Problems Solved |
|-----|-------|-------------|---------------|-----------------|
| 8 | Linked Lists Basics | Singly linked list creation, traversal, insertion, deletion | Two-pointer init, dummy node for head removal | 5 |
| 9 | Linked Lists Advanced | Cycle detection, reversing, merging sorted lists | Fast/slow pointers, prev-curr-next reversal | 5 |
| 10 | Stacks & Queues Basics | Stack LIFO, Queue FIFO, monotonic stack intro | Push/pop for brackets, enqueue/dequeue for BFS | 5 |
| 11 | Stacks & Queues Advanced | Monotonic stack, sliding window, deque, priority queue | Monotonic decreasing/increasing stack patterns | 5 |
| 12 | Review + Mock | Mixed problem solving under time pressure | Pattern selection from combined toolkit | 5 |

### Key Patterns
```
1. Two Pointers
   - Fast/slow for cycle detection
   - Fast/slow for middle element
   - Two pointers for merge

2. Dummy Node
   - Handle edge cases
   - Simplify head operations

3. Monotonic Stack
   - Next greater/smaller element
   - Sliding window maximum
   - Largest rectangle in histogram

4. BFS/DFS
   - Level order traversal
   - Connected components
   - Shortest path
```

### Time Complexity Summary
```
Operation           Time
─────────────────────────
Stack push/pop      O(1)
Queue enqueue/dequeue O(1)
Linked list access  O(n)
Linked list insert  O(1) at head
BFS/DFS             O(V + E)
```

---

## Part 2: Pattern Cheat-Sheets

### Monotonic Stack Pattern Cookbook

| Pattern | Direction | Stack Type | When to Use | Time |
|---------|-----------|-----------|-------------|------|
| Next Greater Element | Left to right | Decreasing | Find next larger for each element | O(n) |
| Next Smaller Element | Left to right | Increasing | Find next smaller for each element | O(n) |
| Previous Greater Element | Right to left | Decreasing | Mirror of next greater, scan right-to-left | O(n) |
| Previous Smaller Element | Right to left | Increasing | Mirror of next smaller, scan right-to-left | O(n) |
| Sliding Window Maximum | Left to right | Decreasing | Fixed window, maintain max at front | O(n) |
| Sliding Window Minimum | Left to right | Increasing | Fixed window, maintain min at front | O(n) |
| Histogram Rectangle | Left to right | Increasing | Pop when current > top, compute area | O(n) |
| Rain Water Trapping | Left to right + right pass | Two arrays or stack | Water trapped between bars | O(n) |

### Monotonic Stack Decision Tree

```
Problem asks for "next greater/smaller"?
  YES -> Scan left to right, push indices, pop when condition met
  NO  -> Problem asks about range maximum/minimum?
           YES -> Deque-based sliding window
           NO  -> Problem involves areas/rectangles?
                    YES -> Increasing stack, pop-and-compute area pattern
                    NO  -> Consider two-pass or auxiliary arrays
```

### Queue Variants Cheat-Sheet

| Variant | Underlying Structure | Push | Pop | Peek | Use Case |
|---------|---------------------|------|-----|------|----------|
| Simple Queue | Array or Linked List | O(1) amortized | O(1) | O(1) | BFS, task scheduling |
| Circular Queue | Fixed-size array | O(1) | O(1) | O(1) | Buffer, round-robin scheduling |
| Deque | Doubly linked list or ring buffer | O(1) | O(1) | O(1) | Sliding window, palindrome check |
| Priority Queue (Min-Heap) | Binary heap | O(log n) | O(log n) | O(1) | Dijkstra, top-K, merge K sorted |
| Priority Queue (Max-Heap) | Binary heap | O(log n) | O(log n) | O(1) | Scheduling, median maintenance |
| Monotonic Queue | Deque | O(1) amortized | O(1) | O(1) | Sliding window max/min |

### Stack vs Queue Decision Guide

```
Need LIFO ordering?
  YES -> Stack
         Need min/max in O(1)? -> Min-stack with auxiliary stack
         Need to process nested structure? -> Stack with state tracking
  NO  -> Need FIFO ordering?
           YES -> Queue
                  Need priority ordering? -> Priority Queue (heap)
                  Need sliding window extremum? -> Deque or Monotonic Queue
                  Need circular buffer? -> Circular Queue
           NO  -> Consider if the problem is actually a stack/queue problem
```

---

## Part 3: Mock Problems (3 hours)

### Problem 1: Reverse Linked List (Easy)
```
Reverse a linked list.

Input: 1 -> 2 -> 3 -> 4 -> 5
Output: 5 -> 4 -> 3 -> 2 -> 1
```

**Solution O(n)**
```python
def reverse_list(head):
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    return prev
```

### Problem 2: Valid Parentheses (Easy)
```
Check if string has valid parentheses.

Input: s = "([]){}"
Output: true
```

**Solution O(n)**
```python
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            top = stack.pop() if stack else '#'
            if mapping[char] != top:
                return False
        else:
            stack.append(char)
    
    return not stack
```

### Problem 3: Merge Two Sorted Lists (Easy)
```
Merge two sorted linked lists.

Input: 1 -> 2 -> 4, 1 -> 3 -> 4
Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4
```

**Solution O(n + m)**
```python
def merge_two_lists(l1, l2):
    dummy = Node(0)
    current = dummy
    
    while l1 and l2:
        if l1.data < l2.data:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    
    current.next = l1 or l2
    return dummy.next
```

### Problem 4: Implement Stack using Queues (Easy)
```
Implement stack using queues.

Input:
push(1)
push(2)
pop() -> 2
```

**Solution O(1) amortized**
```python
from collections import deque

class MyStack:
    def __init__(self):
        self.q = deque()
    
    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())
    
    def pop(self):
        return self.q.popleft()
    
    def top(self):
        return self.q[0]
    
    def empty(self):
        return len(self.q) == 0
```

### Problem 5: Number of Islands (Medium)
```
Count number of islands in grid.

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

**Solution O(m * n)**
```python
def num_islands(grid):
    if not grid:
        return 0
    
    count = 0
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                dfs(grid, i, j)
                count += 1
    
    return count

def dfs(grid, i, j):
    if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] != '1':
        return
    
    grid[i][j] = '0'
    
    dfs(grid, i + 1, j)
    dfs(grid, i - 1, j)
    dfs(grid, i, j + 1)
    dfs(grid, i, j - 1)
```

---

## Part 4: Must-Know Problems (12 Total)

### Problem 1: Next Greater Element (LC 496)
**Approach:** Single pass left-to-right with monotonic decreasing stack. Push indices, pop when current value exceeds top.
**Complexity:** O(n) time, O(n) space.
**Sketch:** `stack holds indices of elements lacking their NGE yet; on each pop the current index is the answer.`

### Problem 2: Daily Temperatures (LC 739)
**Approach:** Monotonic decreasing stack storing indices. When current temp exceeds stack top, that day waits current_index - stack_top_index days.
**Complexity:** O(n) time, O(n) space.
**Sketch:** `push index i; while stack top temp < current, pop and record diff in answer array.`

### Problem 3: Largest Rectangle in Histogram (LC 84)
**Approach:** Monotonic increasing stack of indices. On pop, compute width as current_index minus new_top_minus_1, height as popped bar height.
**Complexity:** O(n) time, O(n) space.
**Sketch:** `push sentinel 0; for each bar, pop taller bars and compute area = height * (i - stack[-1] - 1).`

### Problem 4: Trapping Rain Water (LC 42)
**Approach:** Two-pointer approach tracking left_max and right_max. Water at index i equals min(left_max, right_max) - height[i].
**Complexity:** O(n) time, O(1) space.
**Sketch:** `move the pointer with smaller max, accumulate water when max > current height.`

### Problem 5: Min Stack (LC 155)
**Approach:** Auxiliary min-stack mirrors main stack, top of min-stack always holds current minimum.
**Complexity:** O(1) for push, pop, top, getMin. O(n) space.
**Sketch:** `on push, also push min(val, min_stack.top()); on pop, pop both stacks.`

### Problem 6: Sliding Window Maximum (LC 239)
**Approach:** Deque maintaining indices of elements in decreasing order. Front is always current window max. Remove indices outside window from front.
**Complexity:** O(n) time, O(k) space.
**Sketch:** `for each element, pop smaller rear elements from deque, push current; pop front if index < i - k + 1.`

### Problem 7: Implement Queue using Stacks (LC 232)
**Approach:** Two stacks: stack_in for push, stack_out for pop/peek. Transfer from stack_in to stack_out only when stack_out is empty.
**Complexity:** O(1) amortized per operation.
**Sketch:** `pop/peek drains stack_out first; if empty, pour all from stack_in then pop.`

### Problem 8: Evaluate Reverse Polish Notation (LC 150)
**Approach:** Stack-based evaluation. Push numbers, on operator pop two operands and push result.
**Complexity:** O(n) time, O(n) space.
**Sketch:** `token is number -> push; token is operator -> b=pop(), a=push(a op b).`

### Problem 9: Decode String (LC 394)
**Approach:** Two stacks: one for repeat counts, one for string fragments. On ']', pop count and fragment, repeat and append to previous.
**Complexity:** O(n * max_k) time, O(n + sum_of_depths) space.
**Sketch:** `digits -> accumulate number; '[' -> push count and reset string; ']' -> pop, repeat, concatenate.`

### Problem 10: Linked List Cycle (LC 141)
**Approach:** Floyd's tortoise and hare. Slow moves 1 step, fast moves 2 steps. If they meet, cycle exists.
**Complexity:** O(n) time, O(1) space.
**Sketch:** `while fast and fast.next: slow=slow.next; fast=fast.next.next; if slow==fast return True.`

### Problem 11: LRU Cache (LC 146)
**Approach:** Hash map mapping keys to doubly-linked list nodes. Move accessed node to head on get; evict tail on capacity exceed.
**Complexity:** O(1) for get and put.
**Sketch:** `dict maps key->node; doubly linked list orders by recency; move_to_head on access, pop_tail on overflow.`

### Problem 12: Remove K Digits (LC 402)
**Approach:** Monotonic increasing stack. Remove digits from stack top while current digit is smaller and k > 0.
**Complexity:** O(n) time, O(n) space.
**Sketch:** `for each digit, while stack and k>0 and top>digit, pop; push digit; trim leading zeros from result.`

---

## Part 5: Common Mistakes

1. **Forgetting to handle empty input.** Always check if the list, string, or grid is empty before entering your main loop or recursive calls.

2. **Off-by-one in monotonic stack index arithmetic.** When computing widths in histogram or rain water problems, the formula is `i - stack[-1] - 1`, not `i - stack[-1]`.

3. **Confusing monotonic increasing with monotonic decreasing.** Increasing stack pops larger elements (finds next smaller); decreasing stack pops smaller elements (finds next greater). Mixing them up silently produces wrong answers.

4. **Popping from empty stack without guard.** Always check `if stack` before calling `stack.pop()`. A missing guard causes a runtime error on edge inputs like `")"` or `"("`.

5. **Mutating the input linked list without restoring it.** In problems like Number of Islands, marking visited cells as `'0'` is fine locally, but if the caller needs the original grid, clone it first.

6. **Using recursion for deep linked lists or deep stacks.** Python's default recursion limit is 1000. For linked lists or monotonic stack simulations that may exceed this, convert to iterative to avoid `RecursionError`.

7. **Not clearing the deque of out-of-window indices in sliding window max.** Forgetting to pop from the front when `deque[0] < i - k + 1` means stale indices remain and produce incorrect maximums.

8. **Priority queue comparison failures with tuples.** When pushing objects into a heap, include a tiebreaker (like an incrementing index) to avoid comparison errors between objects of the same priority.

9. **Reversing a linked list without updating the tail reference.** After reversal, the original head becomes the tail. If you need to append something, reference the old head, not the new head.

10. **O(n^2) monotonic stack by rescanning.** If you scan the array once but also inner-loop through the stack for each element, you lose the O(n) guarantee. Each element is pushed and popped at most once.

11. **Treating queue as stack or vice versa.** Using append+pop on a list implements a stack (LIFO). For a queue you need popleft (deque) or index-based dequeue. Confusing these silently processes elements in the wrong order.

12. **Ignoring the difference between amortized and worst-case.** Two-stack queue implementation is O(1) amortized per operation, but a single pop can be O(n). Know whether your interview requires strict worst-case guarantees.

---

## Part 6: Mock Interview (1 hour)

### Mock Question 1
```
Given a linked list, swap every two adjacent nodes.

Input: 1 -> 2 -> 3 -> 4
Output: 2 -> 1 -> 4 -> 3
```

**Solution O(n)**
```python
def swap_pairs(head):
    dummy = Node(0)
    dummy.next = head
    prev = dummy
    
    while prev.next and prev.next.next:
        first = prev.next
        second = first.next
        
        first.next = second.next
        second.next = first
        prev.next = second
        
        prev = first
    
    return dummy.next
```

### Mock Question 2
```
Implement a queue using two stacks.

Input:
push(1)
push(2)
pop() -> 1
```

**Solution O(1) amortized**
```python
class MyQueue:
    def __init__(self):
        self.stack_in = []
        self.stack_out = []
    
    def push(self, x):
        self.stack_in.append(x)
    
    def pop(self):
        self.peek()
        return self.stack_out.pop()
    
    def peek(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out[-1]
    
    def empty(self):
        return not self.stack_in and not self.stack_out
```

---

## Part 7: Weekly Quiz (5 MCQs)

**Q1.** In a monotonic decreasing stack used to find the next greater element, what happens when the current array element is greater than the stack top?
(a) Push the current element without popping.
(b) Pop all elements smaller than current and record them as answered. Then push current.
(c) Ignore the current element entirely.
(d) Clear the entire stack and start over.

**Answer: B**

**Q2.** What is the time complexity of finding the next greater element for every element in an array using a monotonic stack?
(a) O(n log n)
(b) O(n^2)
(c) O(n)
(d) O(1) amortized only

**Answer: C**

**Q3.** In the LRU Cache implementation, which two data structures are combined to achieve O(1) get and put?
(a) Stack and Queue
(b) Hash Map and Doubly Linked List
(c) Heap and Hash Map
(d) Two Stacks

**Answer: B**

**Q4.** When implementing a sliding window maximum using a deque, why do you remove elements from the front of the deque?
(a) To maintain sorted order.
(b) To remove indices that have fallen outside the current window.
(c) To keep the deque size constant at 1.
(d) To free memory for new elements.

**Answer: B**

**Q5.** What is the space complexity of the two-pointer approach to the Trapping Rain Water problem?
(a) O(n)
(b) O(log n)
(c) O(1)
(d) O(n^2)

**Answer: C**

---

## Part 8: Week 2 Summary

### Problems Solved
```
Day 8: 5 problems (Linked Lists Basics)
Day 9: 5 problems (Linked Lists Advanced)
Day 10: 5 problems (Stacks & Queues Basics)
Day 11: 5 problems (Stacks & Queues Advanced)
Day 12: 5 problems (Review + Mock)

Total: 25 problems
```

### Key Takeaways
```
1. Use two pointers for cycle/middle detection
2. Use dummy node for edge cases
3. Use monotonic stack for next greater/smaller
4. Use queue for BFS traversal
5. Practice both stack and queue implementations
```

### What to Review Next
- Revisit any monotonic stack problem where width calculation felt unintuitive (histogram, rain water).
- Redo LRU Cache from scratch without looking at the solution; focus on the doubly-linked list pointer manipulation.
- Practice converting a recursive DFS on linked list to iterative with an explicit stack.
- Time yourself on 3 random problems from Days 8-11 to check if you are under 20 minutes each.
- Move to Week 3: Trees + Graphs, which builds directly on the DFS/BFS concepts from this week.

---

## Next Step

**Start Week 3: Trees + Graphs**
