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

### Problem 6: Delete Node in a Linked List
```
Delete a node given only access to that node.

Input: node = 5 (from 4→5→1→9)
Output: 4→1→9
```

**Solution O(1)**
```python
def delete_node(node):
    node.data = node.next.data
    node.next = node.next.next
```

### Problem 7: Palindrome Linked List
```
Check if a linked list is a palindrome.

Input: 1 → 2 → 2 → 1
Output: True
```

**Solution O(n), slow-fast + reverse**
```python
def is_palindrome(head):
    slow = fast = head
    # find middle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # reverse second half
    prev = None
    while slow:
        nxt = slow.next
        slow.next = prev
        prev = slow
        slow = nxt
    # compare
    left, right = head, prev
    while right:
        if left.data != right.data:
            return False
        left = left.next
        right = right.next
    return True
```

### Problem 8: Remove Duplicates from Sorted List
```
Remove duplicates keeping one copy.

Input: 1 → 1 → 2 → 3 → 3
Output: 1 → 2 → 3
```

**Solution O(n)**
```python
def delete_duplicates(head):
    current = head
    while current and current.next:
        if current.data == current.next.data:
            current.next = current.next.next
        else:
            current = current.next
    return head
```

### Problem 9: Intersection of Two Linked Lists
```
Find the node where two lists intersect.

Input: common = 8 → 4 → 5; A = 4→1→8..., B = 5→6→1→8...
Output: node 8
```

**Solution O(n+m), two-pointer**
```python
def get_intersection_node(headA, headB):
    if not headA or not headB:
        return None
    a, b = headA, headB
    while a != b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a
```

### Problem 10: Rotate List
```
Rotate list to the right by k places.

Input: 1 → 2 → 3 → 4 → 5, k = 2
Output: 4 → 5 → 1 → 2 → 3
```

**Solution O(n)**
```python
def rotate_right(head, k):
    if not head or not head.next:
        return head
    length, tail = 1, head
    while tail.next:
        tail = tail.next
        length += 1
    k %= length
    if k == 0:
        return head
    # make it circular
    tail.next = head
    for _ in range(length - k):
        tail = tail.next
    new_head = tail.next
    tail.next = None
    return new_head
```

---

## Part 4: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Losing reference to next node when reversing
current.next = prev  # before this, save next_node!
# ✅ Always save next = current.next before breaking the link

# ❌ Mistake 2: Not handling empty list / single node
# Always check if head is None

# ❌ Mistake 3: Off-by-one in remove_nth_from_end
# Use a dummy node to avoid removing head edge case

# ❌ Mistake 4: Modifying list recursively → recursion depth (cycle!)
# Iterative is safer for linked lists

# ❌ Mistake 5: Forgetting data type in Node comparison
# Use .data not == on nodes (unless __eq__ defined)

# ❌ Mistake 6: Infinite loop in cycle detection without fast.next check
while fast and fast.next:  # always guard fast.next
```

---

## Part 5: Template Cheat Sheet

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Iterate
def traverse(head):
    cur = head
    while cur:
        process(cur)
        cur = cur.next

# Reverse in-place
def reverse(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev

# Slow/fast (middle, cycle)
def slow_fast(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow  # middle

# Dummy node (handles head removal cleanly)
def with_dummy(head):
    dummy = Node(0)
    dummy.next = head
    prev = dummy
    # ... mutate prev.next ...
    return dummy.next

# Two-list merge
def merge(a, b):
    dummy = Node(0)
    cur = dummy
    while a and b:
        if a.data < b.data:
            cur.next = a; a = a.next
        else:
            cur.next = b; b = b.next
        cur = cur.next
    cur.next = a or b
    return dummy.next
```

---

## Part 6: Interview Questions (30 minutes)

### Q1: What is a linked list?
**Answer:** Data structure where elements are stored in nodes, each pointing to the next node. Non-contiguous memory.

### Q2: Array vs Linked List?
**Answer:**
- Array: Fast access O(1), slow insert/delete O(n), contiguous
- Linked List: Slow access O(n), fast insert/delete O(1) at known position, non-contiguous

### Q3: How to reverse a linked list?
**Answer:** Three pointers: prev, current, next. Save next before redirecting current.next to prev.

### Q4: How to detect cycle?
**Answer:** Floyd's cycle detection (slow and fast pointers). If they meet, there's a cycle.

### Q5: How to find middle element?
**Answer:** Slow/fast pointer — fast moves twice as fast; when fast reaches end, slow is at middle.

### Q6: Why use a dummy node?
**Answer:** Simplifies edge cases where the head itself gets removed or modified; returns `dummy.next` as the new head.

### Q7: What's the time and space complexity of detecting a cycle?
**Answer:** O(n) time, O(1) space (tortoise and hare). A hash-set approach is O(n) time O(n) space.

### Q8: How to find the start of a cycle?
**Answer:** After slow/fast meet, reset one to head, move both one step at a time; they meet at cycle start.

### Q9: How do you check if two lists intersect?
**Answer:** Two-pointer: advance both, switch to the other list's head when hitting None; they meet at intersection.

### Q10: Iterative vs recursive approaches to linked list?
**Answer:** Iterative uses O(1) space, avoids stack overflow. Recursive is cleaner for some problems but O(n) stack space — risky for large/cyclic lists.

### Q11: What is a doubly linked list advantage?
**Answer:** Can traverse both directions; delete a node O(1) without needing previous pointer. Used in LRU cache.

---

## Part 7: 20+ Practice Problems

```
Easy:
1. Reverse linked list (LC 206)
2. Merge two sorted lists (LC 21)
3. Linked list cycle (LC 141)
4. Middle of linked list (LC 876)
5. Delete node in linked list (LC 237)
6. Remove duplicates from sorted list (LC 83)
7. Intersection of two linked lists (LC 160)

Medium:
8. Remove nth node from end (LC 19)
9. Palindrome linked list (LC 234)
10. Add two numbers (LC 2)
11. Rotate list (LC 61)
12. Odd even linked list (LC 328)
13. Swap nodes in pairs (LC 24)
14. Sort list (LC 148)
15. Copy list with random pointer (LC 138)

Hard:
16. Reverse nodes in k-group (LC 25)
17. Merge k sorted lists (LC 23)
18. LRU cache (LC 146)
19. Flip binary tree to match (LC 971)
20. Split linked list in parts (LC 725)
```

---

## Summary

```
Today's Topics:
- Linked list basics
- Singly linked list operations
- 10 problems solved
- Common mistakes + templates

Key Takeaways:
- Use two pointers for cycle detection
- Use dummy node for edge cases
- Save next before redirecting pointers
- Practice pointer manipulation
```
