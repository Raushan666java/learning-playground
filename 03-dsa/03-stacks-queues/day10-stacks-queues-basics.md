# Day 10 — Stacks & Queues Basics

---

## Learning Objectives
- Understand Stack and Queue structures
- Master common stack/queue operations
- Learn when to use each data structure
- Practice with 5 problems

---

## Part 1: Stack Concept (30 minutes)

### What is a Stack?
```
Stack: LIFO (Last In First Out)

Push: Add to top
Pop: Remove from top
Peek: View top element

Push → [10]
Push → [10, 20]
Push → [10, 20, 30]
Pop  → [10, 20]  (30 removed)
```

### Stack Implementation
```python
class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# Usage
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print(stack.pop())   # 30
print(stack.peek())  # 20
print(stack.size())  # 2
```

---

## Part 2: Queue Concept (30 minutes)

### What is a Queue?
```
Queue: FIFO (First In First Out)

Enqueue: Add to back
Dequeue: Remove from front
Peek: View front element

Enqueue → [10]
Enqueue → [10, 20]
Enqueue → [10, 20, 30]
Dequeue → [20, 30]  (10 removed)
```

### Queue Implementation
```python
from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# Usage
queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue.dequeue())  # 10
print(queue.peek())     # 20
print(queue.size())     # 2
```

---

## Part 3: Problem Solving (3 hours)

### Problem 1: Valid Parentheses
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

# Test
print(is_valid("([]){}"))  # True
print(is_valid("([)]"))    # False
```

### Problem 2: Min Stack
```
Design stack that supports push, pop, top, and getMin in O(1).

Input:
push(1), push(2), push(0)
getMin() → 0
pop()
getMin() → 1
```

**Solution O(1)**
```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val):
        self.stack.append(val)
        
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self):
        val = self.stack.pop()
        
        if val == self.min_stack[-1]:
            self.min_stack.pop()
        
        return val
    
    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]

# Test
ms = MinStack()
ms.push(1)
ms.push(2)
ms.push(0)
print(ms.getMin())  # 0
ms.pop()
print(ms.getMin())  # 1
```

### Problem 3: Implement Queue using Stacks
```
Implement queue using two stacks.

Input:
MyQueue q;
q.push(1);
q.push(2);
q.peek() → 1
q.pop() → 1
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

### Problem 4: Evaluate Reverse Polish Notation
```
Evaluate arithmetic expression in reverse polish notation.

Input: tokens = ["2", "1", "+", "3", "*"]
Output: 9 ((2 + 1) * 3)
```

**Solution O(n)**
```python
def eval_rpn(tokens):
    stack = []
    operators = {'+', '-', '*', '/'}
    
    for token in tokens:
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    
    return stack[0]

# Test
print(eval_rpn(["2", "1", "+", "3", "*"]))  # 9
print(eval_rpn(["4", "13", "5", "/", "+"]))  # 6
```

### Problem 5: Daily Temperatures
```
Find number of days to wait for warmer temperature.

Input: temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]
```

**Solution O(n) — monotonic stack**
```python
def daily_temperatures(temperatures):
    n = len(temperatures)
    result = [0] * n
    stack = []
    
    for i in range(n):
        while stack and temperatures[i] > temperatures[stack[-1]]:
            j = stack.pop()
            result[j] = i - j
        
        stack.append(i)
    
    return result

# Test
print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
# [1, 1, 4, 2, 1, 1, 0, 0]
```

### Problem 6: Next Greater Element I
```
Find next greater element for each element from nums1 in nums2.

Input: nums1 = [4,1,2], nums2 = [1,3,4,2]
Output: [-1,3,-1]
```

**Solution O(n+m) — monotonic stack + map**
```python
def next_greater_element(nums1, nums2):
    nge = {}
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:
            nge[stack.pop()] = num
        stack.append(num)
    return [nge.get(num, -1) for num in nums1]
```

### Problem 7: Implement Stack using Queues
```
Implement stack using only queue operations.

Input: push(1), push(2), top()→2, pop()→2
```

**Solution O(n) push, O(1) pop**
```python
from collections import deque

class MyStack:
    def __init__(self):
        self.q = deque()
    
    def push(self, x):
        self.q.append(x)
        # rotate so newest is at front
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())
    
    def pop(self):
        return self.q.popleft()
    
    def top(self):
        return self.q[0]
    
    def empty(self):
        return not self.q
```

### Problem 8: Remove All Adjacent Duplicates
```
Remove adjacent duplicates repeatedly until stable.

Input: s = "abbaca"
Output: "ca"
```

**Solution O(n)**
```python
def remove_duplicates(s):
    stack = []
    for c in s:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack)

print(remove_duplicates("abbaca"))  # "ca"
```

### Problem 9: Baseball Game / Score Stack
```
Compute final score from operations.

Input: ops = ["5","2","C","D","+"]
Output: 30
```

**Solution O(n)**
```python
def cal_points(ops):
    stack = []
    for op in ops:
        if op == 'C':
            stack.pop()
        elif op == 'D':
            stack.append(2 * stack[-1])
        elif op == '+':
            stack.append(stack[-1] + stack[-2])
        else:
            stack.append(int(op))
    return sum(stack)
```

### Problem 10: Backspace String Compare
```
Compare two strings after applying backspaces (#).

Input: s = "ab#c", t = "ad#c"
Output: True (both "ac")
```

**Solution O(n+m)**
```python
def backspace_compare(s, t):
    def build(st):
        stack = []
        for c in st:
            if c == '#':
                if stack:
                    stack.pop()
            else:
                stack.append(c)
        return ''.join(stack)
    return build(s) == build(t)

print(backspace_compare("ab#c", "ad#c"))  # True
```

---

## Part 4: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Not checking if stack is empty before access
stack.pop()   # IndexError on empty!
# ✅ Guard: if stack: ...

# ❌ Mistake 2: Using list as queue (O(n) pop(0))
queue = []
queue.pop(0)   # O(n) shift!
# ✅ Use collections.deque (O(1) popleft)

# ❌ Mistake 3: Forgetting negative numbers in RPN division
# Use int(a/b) to truncate toward zero, not // (floors)

# ❌ Mistake 4: MinStack — forgetting <= in push (allows duplicates)
if val <= self.min_stack[-1]:   # use <= not <
    self.min_stack.append(val)

# ❌ Mistake 5: Monotonic stack — pushing index instead of value
# Store indices when you need distances (daily temps)
```

---

## Part 5: Template Cheat Sheet

```python
# Monotonic increasing stack (next smaller / prev greater)
stack = []
for i, x in enumerate(arr):
    while stack and arr[stack[-1]] >= x:
        stack.pop()
    # stack[-1] is next smaller's index
    stack.append(i)

# Monotonic decreasing stack (next greater element)
stack = []
for i, x in enumerate(arr):
    while stack and arr[stack[-1]] < x:
        nge[stack.pop()] = x
    stack.append(i)

# Two-stack queue
in_stack, out_stack = [], []
# push -> in_stack.append; pop -> move in->out when out empty

# Min stack: parallel stack tracking running min
```

---

## Part 6: Interview Questions (30 minutes)

### Q1: What is a stack?
**Answer:** LIFO (Last In First Out) — add/remove from top. O(1) push/pop/peek.

### Q2: What is a queue?
**Answer:** FIFO (First In First Out) — add to back, remove from front. O(1) enqueue/dequeue with deque.

### Q3: When to use stack?
**Answer:** Undo operations, function call stack (recursion), parentheses matching, expression evaluation, DFS, monotonic stack for next greater/smaller.

### Q4: When to use queue?
**Answer:** BFS, scheduling, task/order processing, streaming buffers, breadth-first algorithms.

### Q5: How to implement queue using stacks?
**Answer:** Two stacks — push into `in`; pop moves all from `in` to `out` (reversing order) then pops from `out`. Amortized O(1).

### Q6: What is a monotonic stack?
**Answer:** A stack that maintains increasing/decreasing order. Used to find next greater/smaller element in O(n) instead of O(n²).

### Q7: List some real-world uses of queues (from your own work).
**Answer:** Message queues (RabbitMQ/Kafka), task scheduling, request queues, BFS for pathfinding, streaming data buffers.

### Q8: Difference between stack and array?
**Answer:** A stack is an abstract data type with restricted operations (push/pop). An array is a raw contiguous storage with arbitrary access. Stacks are often implemented on arrays.

### Q9: What are the directions of LIFO/FIFO and give an example each?
**Answer:** LIFO: browser back button. FIFO: printer queue / people queuing.

### Q10: How do you detect balanced parentheses with multiple bracket types?
**Answer:** Stack; push open brackets, pop and compare mapping on close brackets; mismatched or non-empty stack → invalid.

---

## Summary

```
Today's Topics:
- Stack and Queue basics
- When to use each
- 10 problems solved
- Common mistakes + templates

Key Takeaways:
- Stack: LIFO for DFS, undo, parentheses
- Queue: FIFO for BFS, scheduling
- Use monotonic stack for next greater/smaller element
- Use deque for O(1) queue operations
- Track running min with a parallel stack
```
