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

**Solution O(n)**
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

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is a stack?
**Answer:** LIFO data structure - last element added is first removed.

### Q2: What is a queue?
**Answer:** FIFO data structure - first element added is first removed.

### Q3: When to use stack?
**Answer:** Undo operations, function calls, parentheses matching, DFS.

### Q4: When to use queue?
**Answer:** BFS, scheduling, printing queue, order processing.

### Q5: How to implement queue using stacks?
**Answer:** Use two stacks - one for input, one for output.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Valid Parentheses (Easy) ✅
2. Min Stack (Medium) ✅
3. Queue using Stacks (Easy) ✅
4. Evaluate RPN (Medium) ✅
5. Daily Temperatures (Medium) ✅
```

### Tomorrow's Preview
```
Day 11: Stacks & Queues Advanced
- Sliding window maximum
- Largest rectangle in histogram
- Alien dictionary
- BFS with queue
```

---

## Summary

```
Today's Topics:
- Stack and Queue basics
- When to use each
- 5 problems solved

Key Takeaways:
- Stack: LIFO for DFS, undo, parentheses
- Queue: FIFO for BFS, scheduling
- Use monotonic stack for next greater/smaller element
```
