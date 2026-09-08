# Day 9 — Linked Lists Advanced

---

## Learning Objectives
- Master advanced linked list problems
- Learn to handle complex pointer manipulations
- Practice with 5 problems

---

## Part 1: Advanced Patterns (1 hour)

### Linked List Patterns
```
1. Dummy Node - Handle edge cases
2. Two Pointers - Fast/slow, merge
3. Recursive - Elegant solutions
4. In-place - Modify without extra space
```

### When to Use Each Pattern
```
Dummy Node: When head might change
Two Pointers: Cycle, middle, distance
Recursive: Reversal, merge
In-place: Space optimization
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Add Two Numbers
```
Add two numbers represented as linked lists.

Input: (2 → 4 → 3) + (5 → 6 → 4)
Output: 7 → 0 → 8 (342 + 465 = 807)
```

**Solution O(n)**
```python
def add_two_numbers(l1, l2):
    dummy = Node(0)
    current = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val1 = l1.data if l1 else 0
        val2 = l2.data if l2 else 0
        
        total = val1 + val2 + carry
        carry = total // 10
        current.next = Node(total % 10)
        
        current = current.next
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    
    return dummy.next
```

### Problem 2: Copy List with Random Pointer
```
Copy a linked list with random pointer.

Input: 1 → 2 → 3, with random pointers
Output: New copy of the list
```

**Solution O(n)**
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.random = None

def copy_random_list(head):
    if not head:
        return None
    
    mapping = {}
    current = head
    
    while current:
        mapping[current] = Node(current.data)
        current = current.next
    
    current = head
    while current:
        if current.next:
            mapping[current].next = mapping[current.next]
        if current.random:
            mapping[current].random = mapping[current.random]
        current = current.next
    
    return mapping[head]
```

### Problem 3: LRU Cache
```
Design LRU cache with O(1) get and put.

Input:
LRUCache(2)
put(1, 1)
put(2, 2)
get(1) → 1
put(3, 3) → evicts key 2
get(2) → -1
```

**Solution O(1)**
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

# Test
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # 1
cache.put(3, 3)
print(cache.get(2))  # -1
```

### Problem 4: Merge k Sorted Lists
```
Merge k sorted linked lists.

Input: [1 → 4 → 5, 1 → 3 → 4, 2 → 6]
Output: 1 → 1 → 2 → 3 → 4 → 4 → 5 → 6
```

**Solution O(n log k)**
```python
import heapq

def merge_k_lists(lists):
    heap = []
    
    for i, l in enumerate(lists):
        if l:
            heapq.heappush(heap, (l.data, i, l))
    
    dummy = Node(0)
    current = dummy
    
    while heap:
        val, i, node = heapq.heappop(heap)
        current.next = Node(val)
        current = current.next
        
        if node.next:
            heapq.heappush(heap, (node.next.data, i, node.next))
    
    return dummy.next
```

### Problem 5: Reorder List
```
Reorder list: L0 → Ln → L1 → Ln-1 → ...

Input: 1 → 2 → 3 → 4 → 5
Output: 1 → 5 → 2 → 4 → 3
```

**Solution O(n)**
```python
def reorder_list(head):
    if not head or not head.next:
        return
    
    # Find middle
    slow = head
    fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # Reverse second half
    prev = None
    current = slow.next
    slow.next = None
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    # Merge two halves
    first = head
    second = prev
    
    while second:
        next_first = first.next
        next_second = second.next
        
        first.next = second
        second.next = next_first
        
        first = next_first
        second = next_second
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: How to add two numbers as linked lists?
**Answer:** Iterate both lists, add digits with carry.

### Q2: How to copy list with random pointer?
**Answer:** Use hash map to map old nodes to new nodes.

### Q3: What is LRU Cache?
**Answer:** Least Recently Used cache with O(1) operations using OrderedDict.

### Q4: How to merge k sorted lists?
**Answer:** Use min-heap to efficiently merge.

### Q5: How to reorder list?
**Answer:** Find middle, reverse second half, merge alternately.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Add Two Numbers (Medium) ✅
2. Copy List with Random Pointer (Medium) ✅
3. LRU Cache (Medium) ✅
4. Merge k Sorted Lists (Hard) ✅
5. Reorder List (Medium) ✅
```

### Tomorrow's Preview
```
Day 10: Stacks & Queues Basics
- Stack operations
- Queue operations
- Valid parentheses
- Min stack
```

---

## Summary

```
Today's Topics:
- Advanced linked list problems
- Dummy node, two pointers, recursion
- 5 problems solved

Key Takeaways:
- Use dummy node for edge cases
- Use hash map for random pointer
- Use heap for merging k lists
```
