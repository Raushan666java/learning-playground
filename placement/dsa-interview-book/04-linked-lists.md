## Chapter 3: Linked Lists

### 3.1 Theory

The core skill is pointer manipulation without losing references — always use a **dummy head node** for problems that might modify the head, and master the **fast/slow pointer** technique (Floyd's algorithm) for cycle detection, middle-finding, and "Nth from end" problems.

**Company signal:** Common at all levels as an Easy-Medium warm-up problem; Microsoft and Amazon ask these frequently.

### 3.1.1 Singly vs Doubly Linked Lists

**Singly linked list:**
- Each node holds `val` and a single `next` pointer
- Traversal is one-way (head → tail)
- Most interview problems use this
- Reversal requires careful "remember the next before redirecting"

**Doubly linked list:**
- Each node holds `val`, `next`, AND `prev`
- Traversal both ways; O(1) deletion of a known node (no need to find predecessor)
- Used in LRU Cache (eviction needs O(1) unlink from tail) and "design" problems
- Slightly more pointer bookkeeping

**Interview rule of thumb:** problems that name "linked list" on a whiteboard mean singly linked unless stated; problems that need both-direction access (LRU, browser history, undo/redo) hint at doubly linked.

### 3.1.2 The Dummy Head Pattern

When an operation might modify the head (reverse, delete, merge), you're left holding a pointer to the original head, which may no longer point at the new head. The **dummy head** pattern solves this:

```python
dummy = ListNode(0)   # never read, just a stable anchor
dummy.next = head
# ... do work using curr = dummy ...
return dummy.next     # always the real new head
```

This is useful for:
- Deleting the head (Remove Nth Node)
- Reversing the whole list (return `prev`, but dummy helps in partial reverses)
- Merging two lists (dummy accumulates the result)

Without a dummy, you'd need special-case handling for "what if the head is removed?" — the dummy removes that entire class of bugs.

### 3.1.3 Fast/Slow Pointers (Floyd's Algorithm)

A slow pointer moves 1 step, a fast pointer moves 2 steps per iteration.

**Finding the middle:**
- When fast reaches the end, slow is at the middle
- For even-length lists this gives the SECOND (upper) middle with `while fast and fast.next`
- The FIRST (lower) middle uses `while fast.next and fast.next.next` — often exactly what you need before reversing the second half

**Cycle detection:**
- If slow and fast ever meet inside the list, there is a cycle
- Proof: in a cycle, the two pointers close the distance by 1 each step, so they MUST meet within a bounded number of steps

**Finding the cycle start:**
- After they meet, reset one pointer to head and move both at speed 1 — they meet exactly at the cycle entry (see problem 46; the math is a classic)

**Nth from end:**
- Advance fast by n steps first, then move both — when fast hits None, slow is at the Nth-from-end node

### 3.1.4 Reversal (three-pointer strategy)

To reverse a linked list, you walk with three references: `prev`, `curr`, `nxt`.

1. `nxt = curr.next` — save the connection you're about to break
2. `curr.next = prev` — point backward
3. advance `prev, curr = curr, nxt`

This is at the heart of many harder problems (Palindrome, Reorder, Reverse-in-K-groups). Master it so it's reflex. The single most common bug is forgetting step 1, which silently loses the rest of the list.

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

# Reverse list template
def reverse_template(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev

# Dummy-head template
def dummy_head_template(head):
    dummy = ListNode(0)
    dummy.next = head
    curr = dummy
    while curr.next:
        # ... manipulate curr.next ...
        curr = curr.next
    return dummy.next

# Detect cycle template (returns True/False)
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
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
Time O(n), Space O(1). **Pattern:** three-pointer reversal — save `nxt` before overwriting `curr.next`. This is the single most important linked-list operation; every harder list problem decomposes into this + finding a split point.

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
Time O(n), Space O(1). **Pattern:** Floyd's — after meeting, reset one pointer to head, move both at same speed; they meet exactly at the cycle start (provable via distance math: the distance from head to cycle start equals the distance from the meeting point around to the cycle start).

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
Time O(N log k), Space O(k). **Pattern:** heap holding the current head of each list. The `i` in the heap tuple disambiguates ties between equal node values (heapq can't compare two ListNode objects). This is the heap-based solution — also cross-referenced in Chapter 7. An alternative divide-and-conquer merging `mergeTwoLists` pairwise gives O(N log k) with O(1) extra space.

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
Time O(n), Space O(1). **Pattern:** find middle (fast/slow) + reverse second half + merge alternately. The subtle detail: use `while fast.next and fast.next.next` so `slow` lands on the LOWER middle, which is the correct first-half-to-second-half split for the alternate merge.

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
Time O(n), Space O(n). **Pattern:** hashmap from old node to new node, two passes. First pass creates all new nodes; second pass wires up next and random. Any O(1)-space variant interleaves copies (A→A'→B→B'...) and is an advanced alternative worth knowing.

---

**Problem 50: Merge Two Sorted Lists**
```python
def merge_two_lists(list1, list2):
    dummy = ListNode(0)
    curr = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    curr.next = list1 if list1 else list2
    return dummy.next
```
Time O(n + m), Space O(1). **Pattern:** dummy head accumulates the result; the trailing `curr.next = whichever remains` appends the leftover in one line. Compare-and-advance. This is the building block for Merge K Sorted (Problem 47).

---

**Problem 51: Middle of the Linked List**
```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```
Time O(n), Space O(1). **Pattern:** fast/slow — when fast hits the end, slow is at the middle. This variant returns the SECOND middle for even lengths. When a problem needs the FIRST middle (for splitting before reversing), switch the loop condition to `while fast.next and fast.next.next` as in Problem 48.

---

**Problem 52: Linked List Cycle I (detect cycle)**
```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```
Time O(n), Space O(1). **Pattern:** Floyd's cycle detection — if slow and fast ever coincide, a cycle exists. The while-condition `fast and fast.next` protects against the acyclic tail ending run. This is the simpler yes/no version; Problem 46 extends it to locate the entry node.

---

**Problem 53: Remove Nth Node From End**
```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0)
    dummy.next = head
    first = second = dummy
    for _ in range(n + 1):
        first = first.next
    while first:
        first = first.next
        second = second.next
    second.next = second.next.next
    return dummy.next
```
Time O(n), Space O(1). **Pattern:** two pointers with a gap of n — advance `first` n+1 steps first so `second` ends up right before the node to delete. The dummy head makes removing the actual head safe (no special-casing). One pass, no length computation.

---

**Problem 54: Add Two Numbers**
```python
def add_two_numbers(l1, l2):
    dummy = ListNode(0)
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        total = v1 + v2 + carry
        carry = total // 10
        curr.next = ListNode(total % 10)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next
```
Time O(max(n, m)), Space O(max(n, m)). **Pattern:** simulate grade-school addition with a carry; the loop runs while either list OR the carry remains, so a final carry=1 produces an extra node. Note the order is reversed (digits stored least-significant first) making the natural iteration the correct one.

---

**Problem 55: Palindrome Linked List**
```python
def is_palindrome(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    prev = None
    while slow:
        nxt = slow.next
        slow.next = prev
        prev, slow = slow, nxt
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left, right = left.next, right.next
    return True
```
Time O(n), Space O(1). **Pattern:** find middle, reverse the second half in place, then compare halves. Note the reverse uses the plain reversal template (Problem 45). This is the "verify a reversible structure" trick reused by Reorder and Copy problems.

---

### 3.4 Edge Cases & Pitfalls

**Edge cases to always check:**
- **Empty list (head is None)** — every function must handle `None` without dereferencing. Most templates naturally return `None`/a base case.
- **Single node** — fast/slow loops no-op; reversal returns the same node; palindrome compares the single element.
- **Two nodes** — a common "unexpected" case that breaks middle/reversal assumptions.
- **Head removal** — the dummy head pattern exists SPECIFICALLY because deleting `head` is tricky without it.
- **Cycle / infinite loop** — a bug in pointer reassignment (e.g., forgetting to save `nxt`) creates an infinite loop that hangs your interview. Always double-check every `next` reassignment.
- **Losing the head reference** — if you overwrite `head` while walking, you can't get back; save a `dummy` or a separate `curr`.

**Common pitfalls:**
- **Forgetting to save `nxt` before `curr.next` reassignment** — the #1 linked-list bug. The order in `reverse_list` is sacred.
- **Off-by-one in "Nth from end"** — advancing fast by `n` vs `n+1` determines whether `slow` points AT the node or the node BEFORE it (you need "before" to delete).
- **Even-length middle ambiguity** — `while fast and fast.next` gives the second middle; `while fast.next and fast.next.next` gives the first. Choose based on what the problem needs (reorder/palindrome need the first).
- **Reading `.next` on None** — always guard `if node and node.next` before accessing.
- **Not handling a trailing `carry` in Add Two Numbers** — if both lists run out but carry=1, you must still emit a node.
- **Heap tie-breaking in Merge K** — heapq can't compare ListNode objects; always include a unique index in the tuple.

**Cycle-specific pitfall:** when writing cycle detection, ensure the while condition is `fast and fast.next`, not just `fast` — otherwise you may dereference `fast.next.next` when `fast.next` is None.

### 3.5 Mock Drill

**Mock interview sequence (aim 6-10 min each):**
1. Reverse Linked List — then Reverse Linked List in K-Groups (the composition)
2. Detect cycle → find cycle start — walk through the distance proof verbally
3. Middle + reverse + compare → Palindrome
4. Merge Two Lists → Merge K Lists

**Mock interview questions to answer out loud:**
- "Why use a dummy head here?" — because the operation may change the head, and I want a stable anchor.
- "What happens with an even-length list in middle-node?" — this fast/slow with `while fast and fast.next` returns the second middle; to get the first I'd use `while fast.next and fast.next.next`.
- "How do you reverse in one pass with O(1) space?" — I keep three references (prev, curr, nxt), redirect curr.next backward, then advance.
- "Prove the two pointers meet if a cycle exists" — each step, fast's lead over slow grows by 1, so they must coincide in the cycle.

**Debug-with-self-test tip:** before every submission, mentally run a 1-node and a 2-node list through your function and check you don't dereference `None`.

### 3.6 Chapter Quiz

**1. Why is a dummy head node useful?**
(a) It speeds up traversal
(b) It avoids special-casing when the head is modified or removed
(c) It sorts the list automatically
(d) It prevents cycles

**Answer: b**

**2. In fast/slow middle-finding, `while fast and fast.next` returns which middle for an even-length list?**
(a) The first (lower) middle
(b) The second (upper) middle
(c) The head
(d) It fails

**Answer: b**

**3. What is the CRITICAL first step when reversing a list node (before reassigning curr.next)?**
(a) Set curr = head
(b) Save nxt = curr.next
(c) Create a dummy node
(d) Reverse the tail

**Answer: b**

**4. Floyd's cycle detection: after slow and fast meet, how do you find the cycle START?**
(a) Reverse the list
(b) Reset one pointer to head, move both at speed 1 until they meet
(c) Count nodes
(d) You can't

**Answer: b**

**5. In Remove Nth From End, why advance fast by n+1 instead of n?**
(a) To handle empty lists
(b) So slow ends up pointing at the node BEFORE the one to delete
(c) To ensure a cycle
(d) It doesn't matter

**Answer: b**

### 3.7 Exercises

1. Implement `reverse_list` BOTH iteratively and recursively. Compare space usage (recursive uses O(n) stack).

2. Solve "Reverse Linked List II" (reverse from position m to n) — it's reversal + finding the split point.

3. Write palindrome check iteratively (Problem 55), then try a recursive version that compares from both ends using a global pointer.

4. Implement "Swap Nodes in Pairs" using a dummy head and careful step-by-step pointer rewiring.

5. For Add Two Numbers, add support for lists stored most-significant-first (requires reversal first).

6. Trace a 5-node cycle on paper with Floyd's algorithm and verify the cycle-start result matches the head-distance math.

---

### 3.8 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

- **Reverse Linked List** — three pointers prev/curr/next, iterate in place (Full Solution 45 above)
- **Linked List Cycle I** — Floyd's fast/slow, detect loop (Full Solution 52 above)
- **Linked List Cycle II** — after meeting, reset slow to head, walk both one step till they meet (Full Solution 46 above)
- **Merge Two Sorted Lists** — dummy head + two pointers, append the smaller (Full Solution 50 above)
- **Merge K Sorted Lists** — min-heap of heads, or pairwise merge / divide-and-conquer (Full Solution 47 above)
- **Reorder List** — find middle + reverse second half + interleave (Full Solution 48 above)
- **Remove Nth Node From End** — two pointers n apart, or count length (Full Solution 53 above)
- **Add Two Numbers** — carry + dummy head, walk both until both null and carry 0 (Full Solution 54 above)
- **Palindrome Linked List** — middle + reverse second half + compare, or fast/slow (Full Solution 55 above)
- **Copy List with Random Pointer** — interleave clone nodes, then split (Full Solution 49 above)
- **Intersection of Two Linked Lists** — align by length, or pointer A/B walk both lists
- **Odd Even Linked List** — keep even head, link odd.next=even.next, crawl both
- **Flatten a Multilevel DLL** — stack / iterative, flatten children in place
