# Stacks & Queues — DSA Fundamentals

---

## Learning Objectives
- Understand Stack (LIFO) structure
- Understand Queue (FIFO) structure
- Learn common operations and applications
- Practice with real interview problems

---

## 1. Stack (Last In, First Out)

```
Stack: LIFO (Last In, First Out)

Push: Add to top
Pop: Remove from top
Peek: View top element

Stack:
| 40 | ← Top
| 30 |
| 20 |
| 10 |
```

### Implementation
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
print(stack.pop())    # 30
print(stack.peek())   # 20
print(stack.size())   # 2
```

---

## 2. Queue (First In, First Out)

```
Queue: FIFO (First In, First Out)

Enqueue: Add to back
Dequeue: Remove from front
Front: View front element

Queue:
Front → [10, 20, 30, 40] ← Back
```

### Implementation
```python
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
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
print(queue.front())    # 20
print(queue.size())     # 2
```

---

## 3. Stack Applications

### Balanced Parentheses
```python
def is_balanced(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    
    return len(stack) == 0

print(is_balanced("()[]{}"))  # True
print(is_balanced("([)]"))    # False
print(is_balanced("{[]}"))    # True
```

### Reverse String Using Stack
```python
def reverse_string(s):
    stack = []
    for char in s:
        stack.append(char)
    
    reversed_str = ""
    while stack:
        reversed_str += stack.pop()
    
    return reversed_str

print(reverse_string("hello"))  # olleh
```

### Evaluate Expression
```python
def evaluate(expression):
    stack = []
    tokens = expression.split()
    
    for token in tokens:
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
    
    return stack[0]

print(evaluate("2 3 + 4 *"))  # 20 ((2+3)*4)
```

---

## 4. Queue Applications

### BFS (Breadth-First Search)
```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Usage
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

bfs(graph, 'A')  # A B C D E F
```

### Sliding Window Maximum
```python
from collections import deque

def max_sliding_window(nums, k):
    result = []
    dq = deque()
    
    for i in range(len(nums)):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

print(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))  # [3, 3, 5, 5, 6, 7]
```

---

## 5. Monotonic Stack

### Next Greater Element
```python
def next_greater_element(nums):
    result = [-1] * len(nums)
    stack = []
    
    for i in range(len(nums)):
        while stack and nums[stack[-1]] < nums[i]:
            result[stack.pop()] = nums[i]
        stack.append(i)
    
    return result

print(next_greater_element([4, 5, 2, 25]))  # [5, 25, 25, -1]
```

---

## 6. Interview Problems

### Problem 1: Min Stack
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
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self):
        return self.stack[-1]
    
    def get_min(self):
        return self.min_stack[-1]
```

### Problem 2: Implement Queue using Stacks
```python
class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    
    def enqueue(self, x):
        self.stack1.append(x)
    
    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        
        return self.stack2.pop() if self.stack2 else None
```

### Problem 3: Valid Parentheses
```python
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    
    return len(stack) == 0
```

---

## 7. Time Complexity

| Operation | Stack | Queue |
|-----------|-------|-------|
| Push/Enqueue | O(1) | O(1) |
| Pop/Dequeue | O(1) | O(1) |
| Peek/Front | O(1) | O(1) |
| Search | O(n) | O(n) |

---

## 8. Interview Questions

### Q1: What is the difference between stack and queue?
**Answer:** Stack is LIFO, Queue is FIFO.

### Q2: When to use stack?
**Answer:** Undo operations, function calls, balanced parentheses.

### Q3: When to use queue?
**Answer:** BFS, scheduling, printing queue.

### Q4: How to implement queue using stacks?
**Answer:** Use two stacks, one for enqueue, one for dequeue.

### Q5: What is monotonic stack?
**Answer:** Stack that maintains elements in sorted order.

---

## 9. Summary

| Data Structure | Principle | Use Case |
|----------------|-----------|----------|
| Stack | LIFO | Undo, recursion, balanced brackets |
| Queue | FIFO | BFS, scheduling, printing |
| Deque | Both | Sliding window, palindrome |

---

## Next: Trees & Graphs
We'll cover binary trees, BST, and graph algorithms.
