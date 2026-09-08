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

## Part 2: Mock Problems (3 hours)

### Problem 1: Reverse Linked List (Easy)
```
Reverse a linked list.

Input: 1 → 2 → 3 → 4 → 5
Output: 5 → 4 → 3 → 2 → 1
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

Input: 1 → 2 → 4, 1 → 3 → 4
Output: 1 → 1 → 2 → 3 → 4 → 4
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
pop() → 2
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

**Solution O(m × n)**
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

## Part 3: Mock Interview (1 hour)

### Mock Question 1
```
Given a linked list, swap every two adjacent nodes.

Input: 1 → 2 → 3 → 4
Output: 2 → 1 → 4 → 3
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
pop() → 1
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

## Part 4: Week 2 Summary (30 minutes)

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

### Next Week Preview
```
Week 3: Trees + Graphs
- Binary tree traversal
- Binary search tree
- BFS/DFS on trees
- Graph algorithms
```

---

## Next Step

**Start Week 3: Trees + Graphs**

Want me to create the detailed daily lessons?
