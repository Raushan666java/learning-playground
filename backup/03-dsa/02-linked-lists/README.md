# Linked Lists — DSA Fundamentals

---

## Learning Objectives
- Understand Linked List structure
- Master Singly and Doubly Linked Lists
- Learn common operations (insert, delete, reverse)
- Practice with real interview problems

---

## 1. What is a Linked List?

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

---

## 2. Singly Linked List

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

## 3. Doubly Linked List

### Node Structure
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
```

### Doubly Linked List Class
```python
class DoublyLinkedList:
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
        new_node.prev = current
    
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        
        if self.head:
            self.head.prev = new_node
        
        self.head = new_node
    
    def delete(self, data):
        current = self.head
        
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                
                if current.next:
                    current.next.prev = current.prev
                
                return
            
            current = current.next
```

---

## 4. Common Operations

### Reverse Linked List
```python
def reverse(self):
    prev = None
    current = self.head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    self.head = prev
```

### Find Middle Element
```python
def find_middle(self):
    slow = self.head
    fast = self.head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow.data
```

### Detect Cycle
```python
def has_cycle(self):
    slow = self.head
    fast = self.head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False
```

---

## 5. Interview Problems

### Problem 1: Merge Two Sorted Lists
```python
def merge_sorted(l1, l2):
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

### Problem 2: Remove N-th Node from End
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

### Problem 3: Add Two Numbers
```python
def add_two_numbers(l1, l2):
    dummy = Node(0)
    current = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val = carry
        
        if l1:
            val += l1.data
            l1 = l1.next
        
        if l2:
            val += l2.data
            l2 = l2.next
        
        carry = val // 10
        current.next = Node(val % 10)
        current = current.next
    
    return dummy.next
```

---

## 6. Time Complexity

| Operation | Singly | Doubly |
|-----------|--------|--------|
| Access | O(n) | O(n) |
| Search | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert at tail | O(n) | O(1) |
| Delete | O(n) | O(1) |

---

## 7. Interview Questions

### Q1: What is a linked list?
**Answer:** Data structure where elements are stored in nodes, each pointing to the next node.

### Q2: Array vs Linked List?
**Answer:**
- Array: Fast access, slow insert/delete
- Linked List: Slow access, fast insert/delete

### Q3: How to detect cycle?
**Answer:** Floyd's cycle detection (slow and fast pointers).

### Q4: How to find middle element?
**Answer:** Use slow and fast pointer technique.

### Q5: How to reverse a linked list?
**Answer:** Use three pointers: prev, current, next.

---

## 8. Summary

| Operation | Time |
|-----------|------|
| Insert at head | O(1) |
| Insert at tail | O(n) |
| Delete | O(n) |
| Search | O(n) |
| Access | O(n) |

---

## Next: Stacks & Queues
We'll cover stack, queue, and their applications.
