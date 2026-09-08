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

### Problem 6: Sort List (Merge Sort)
```
Sort linked list in O(n log n) time, O(1) space.

Input: 4 → 2 → 1 → 3
Output: 1 → 2 → 3 → 4
```

**Solution O(n log n)**
```python
def sort_list(head):
    if not head or not head.next:
        return head
    # split at middle
    slow = fast = head
    prev = None
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    prev.next = None
    # recursively sort halves
    left = sort_list(head)
    right = sort_list(slow)
    # merge
    return merge_two_lists(left, right)

def merge_two_lists(l1, l2):
    dummy = Node(0)
    cur = dummy
    while l1 and l2:
        if l1.data < l2.data:
            cur.next = l1; l1 = l1.next
        else:
            cur.next = l2; l2 = l2.next
        cur = cur.next
    cur.next = l1 or l2
    return dummy.next
```

### Problem 7: Reverse Nodes in k-Group
```
Reverse nodes in groups of k.

Input: 1 → 2 → 3 → 4 → 5, k = 2
Output: 2 → 1 → 4 → 3 → 5
```

**Solution O(n)**
```python
def reverse_k_group(head, k):
    dummy = Node(0)
    dummy.next = head
    prev = dummy
    
    while True:
        kth = prev
        for _ in range(k):
            if not kth.next:
                return dummy.next
            kth = kth.next
        # reverse from prev.next to kth
        group_start = prev.next
        nxt = kth.next
        # reverse within group
        cur = group_start
        prev_ = nxt
        while cur != nxt:
            tmp = cur.next
            cur.next = prev_
            prev_ = cur
            cur = tmp
        prev.next = kth
        prev = group_start
```

### Problem 8: Odd Even Linked List
```
Group odd-indexed nodes then even-indexed.

Input: 1 → 2 → 3 → 4 → 5
Output: 1 → 3 → 5 → 2 → 4
```

**Solution O(n)**
```python
def odd_even_list(head):
    if not head:
        return head
    odd, even = head, head.next
    even_head = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Not handling carry=1 at end of add_two_numbers
while l1 or l2 or carry:  # include carry in loop condition!

# ❌ Mistake 2: Recursion depth on large lists
# Sort/merge with recursion may overflow for 10^5 nodes

# ❌ Mistake 3: In LRU cache forgetting to move_to_end on get
# get() must refresh recency, otherwise it's just a FIFO cache

# ❌ Mistake 4: In-place modifications without saving next pointers
# Always save the next node before reassigning .next

# ❌ Mistake 5: heap push with only value (collision)
# Also push index so tie-breaking is stable:
heapq.heappush(heap, (node.data, i, node))

# ❌ Mistake 6: Returning head when head may have changed
# Use dummy node and return dummy.next
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: How to add two numbers as linked lists?
**Answer:** Iterate both lists, add digits with carry; loop while either list exists or carry remains.

### Q2: How to copy list with random pointer?
**Answer:** Two-pass with hash map: first pass map old→new nodes, second pass wire next and random. O(n) time and space. Space-optimized: interleave new nodes between originals.

### Q3: What is LRU Cache?
**Answer:** Least Recently Used cache with O(1) get/put. Implemented with a hash map + doubly linked list (or OrderedDict in Python). Accessed keys move to the most-recent end; eviction removes least-recent.

### Q4: How to merge k sorted lists?
**Answer:** Min-heap (O(n log k)) of list heads, pop min, push its next. Alternative: divide-and-conquer pairwise merge.

### Q5: How to reorder list?
**Answer:** Find middle (slow/fast), reverse second half, merge alternately.

### Q6: Why is sorting a linked list O(n log n) but not O(n log n) with random access?
**Answer:** Merge sort works well on lists (no random access needed). Quicksort is poor without indexing. Heapsort can't easily build a heap.

### Q7: What's the difference between singly and doubly linked LRU?
**Answer:** Doubly linked allows O(1) removal of a node given just the node (needs prev). Singly requires reaching the previous node, adding complexity.

### Q8: How do you reverse nodes in k-group in O(1) space?
**Answer:** Iterate group by group; for each group, find the kth node, reverse the segment, and reconnect, keeping a `prev` pointer.

### Q9: Time complexity of merge k sorted lists with heap?
**Answer:** O(n log k) where n = total nodes, k = number of lists — heap operations are O(log k).

### Q10: When would you prefer a linked list over an array in production?
**Answer:** Frequent insertions/deletions at known positions, implementing queues/undolog, LRU caches, where O(1) insert/delete outweighs poor random access.

---

## Part 5: 20+ Practice Problems

```
Advanced Linked List Problems:
1. Add two numbers (LC 2)
2. Add two numbers II (LC 445)
3. Copy list with random pointer (LC 138)
4. LRU cache (LC 146)
5. Merge k sorted lists (LC 23)
6. Reorder list (LC 143)
7. Sort list (LC 148)
8. Reverse nodes in k-group (LC 25)
9. Odd even linked list (LC 328)
10. Swap nodes in pairs (LC 24)
11. Remove zero sum consecutive nodes (LC 1171)
12. Split linked list in parts (LC 725)
13. Next greater node in linked list (LC 1019)
14. Flatten a multilevel doubly linked list (LC 430)
15. Insertion sort list (LC 147)
16. Design a doubly-linked list
17. Merge sort on list (LC 148)
18. Partition list (LC 86)
19. Convert sorted list to BST (LC 109)
20. Linked list cycle II (LC 142)
```

---

## Summary

```
Today's Topics:
- Advanced linked list problems
- Dummy node, two pointers, recursion, heap
- 8 problems solved
- Common mistakes + templates

Key Takeaways:
- Use dummy node for edge cases
- Use hash map for random pointer
- Use heap for merging k lists
- Save next before modifying pointers
- Handle carry/tail edge cases explicitly
```
