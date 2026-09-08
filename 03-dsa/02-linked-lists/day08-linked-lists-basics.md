# Day 8 — Linked Lists Basics

---

## Learning Objectives
- Understand Linked List structure
- Master Singly Linked List operations
- Learn common linked list problems
- Practice with 5 problems

---

## Part 1: Linked List Concept (1 hour)

### What is a Linked List?
```
Linked List: Nodes connected by pointers

[10] → [20] → [30] → [40] → None

Each node contains:
- Data
- Pointer to next node
```

### Array vs Linked List
```
Array:
- Contiguous memory
- Access: O(1)
- Insert/Delete: O(n)

Linked List:
- Non-contiguous memory
- Access: O(n)
- Insert/Delete: O(1) at known position
```

### Node Structure
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Usage
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

# 10 → 20 → 30 → None
```

---

## Part 2: Singly Linked List (1 hour)

### Linked List Class
```python
class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node
    
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def delete(self, data):
        if not self.head:
            return
        
        if self.head.data == data:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
    
    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" → ".join(elements) + " → None")

# Usage
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.prepend(5)
ll.display()  # 5 → 10 → 20 → 30 → None
```

---

## Part 3: Problem Solving (3 hours)

### Problem 1: Reverse Linked List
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

# Test
# 1 → 2 → 3 → 4 → 5 becomes 5 → 4 → 3 → 2 → 1
```

### Problem 2: Merge Two Sorted Lists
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

### Problem 3: Linked List Cycle
```
Detect if linked list has a cycle.

Input: 1 → 2 → 3 → 4 → 2 (cycle)
Output: true
```

**Solution O(n)**
```python
def has_cycle(head):
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False
```

### Problem 4: Remove Nth Node From End
```
Remove nth node from end of list.

Input: 1 → 2 → 3 → 4 → 5, n = 2
Output: 1 → 2 → 3 → 5
```

**Solution O(n)**
```python
def remove_nth_from_end(head, n):
    dummy = Node(0)
    dummy.next = head
    
    fast = slow = dummy
    
    for _ in range(n + 1):
        fast = fast.next
    
    while fast:
        fast = fast.next
        slow = slow.next
    
    slow.next = slow.next.next
    return dummy.next
```

### Problem 5: Find Middle of Linked List
```
Find middle node of linked list.

Input: 1 → 2 → 3 → 4 → 5
Output: 3
```

**Solution O(n)**
```python
def find_middle(head):
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow.data

# Test
# 1 → 2 → 3 → 4 → 5, middle is 3
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is a linked list?
**Answer:** Data structure where elements are stored in nodes, each pointing to the next node.

### Q2: Array vs Linked List?
**Answer:**
- Array: Fast access, slow insert/delete
- Linked List: Slow access, fast insert/delete

### Q3: How to reverse a linked list?
**Answer:** Use three pointers: prev, current, next.

### Q4: How to detect cycle?
**Answer:** Floyd's cycle detection (slow and fast pointers).

### Q5: How to find middle element?
**Answer:** Use slow and fast pointer technique.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Reverse Linked List (Easy) ✅
2. Merge Two Sorted Lists (Easy) ✅
3. Linked List Cycle (Easy) ✅
4. Remove Nth Node From End (Medium) ✅
5. Find Middle of Linked List (Easy) ✅
```

### Tomorrow's Preview
```
Day 9: Linked List Advanced
- Add two numbers
- Copy list with random pointer
- LRU Cache
- Merge k sorted lists
```

---

## Summary

```
Today's Topics:
- Linked list basics
- Singly linked list operations
- 5 problems solved

Key Takeaways:
- Use two pointers for cycle detection
- Use dummy node for edge cases
- Practice pointer manipulation
```
