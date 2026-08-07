## Chapter 3: Linked Lists

### 3.1 Theory
The core skill is pointer manipulation without losing references — always use a **dummy head node** for problems that might modify the head, and master the **fast/slow pointer** technique (Floyd's algorithm) for cycle detection, middle-finding, and "Nth from end" problems.

**Company signal:** Common at all levels as an Easy-Medium warm-up problem; Microsoft and Amazon ask these frequently.

### 3.2 Template
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Fast/Slow pointer template
def fast_slow_template(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow  # slow is now at the middle (or cycle-meeting point)
```

### 3.3 Full Solutions

**Problem 45: Reverse Linked List**
```python
def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```
Time O(n), Space O(1).

---

**Problem 46: Linked List Cycle II (find cycle start)**
```python
def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow == fast:
            ptr = head
            while ptr != slow:
                ptr, slow = ptr.next, slow.next
            return ptr
    return None
```
Time O(n), Space O(1). **Pattern:** Floyd's — after meeting, reset one pointer to head, move both at same speed; they meet exactly at the cycle start (provable via distance math).

---

**Problem 47: Merge K Sorted Lists**
```python
import heapq

def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = ListNode()
    curr = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```
Time O(N log k), Space O(k). **Pattern:** heap holding the current head of each list.

---

**Problem 48: Reorder List (L0→Ln→L1→Ln-1...)**
```python
def reorder_list(head):
    if not head: return
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next

    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt

    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
```
Time O(n), Space O(1). **Pattern:** find middle (fast/slow) + reverse second half + merge alternately.

---

**Problem 49: Copy List with Random Pointer**
```python
def copy_random_list(head):
    if not head: return None
    old_to_new = {}
    curr = head
    while curr:
        old_to_new[curr] = ListNode(curr.val)
        curr = curr.next
    curr = head
    while curr:
        old_to_new[curr].next = old_to_new.get(curr.next)
        old_to_new[curr].random = old_to_new.get(curr.random)
        curr = curr.next
    return old_to_new[head]
```
Time O(n), Space O(n). **Pattern:** hashmap from old node to new node, two passes.

### 3.4 Quick-Fire List
50. Merge Two Sorted Lists — dummy head, compare and advance
51. Remove Nth Node From End — two pointers, gap of n
52. Add Two Numbers — simulate digit addition with carry
53. Palindrome Linked List — find middle + reverse second half + compare
54. Intersection of Two Linked Lists — two pointers, switch heads on reaching end (equalizes distance)
55. Rotate List — find length, connect tail to head, break at new point
56. Odd Even Linked List — two separate chains, merge at end
57. Flatten a Multilevel Doubly Linked List — DFS/stack-based flattening

---
