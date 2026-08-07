## Chapter 14: Design Problems

### 14.1 Theory
Design problems test whether you can combine data structures to hit specific complexity targets. The near-universal answer is **hashmap + [supporting structure]** — doubly linked list for LRU ordering, two heaps for streaming median, array + hashmap for O(1) random access with deletion.

**Company signal:** LRU Cache is asked at nearly every product company at some point in the interview loop — know both the `OrderedDict` shortcut AND the hand-rolled doubly-linked-list version (interviewers often explicitly ask for the latter to test real understanding).

### 14.2 Full Solutions

**Problem 197: LRU Cache (hand-rolled, no OrderedDict — the version interviewers actually want)**
```python
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()  # dummy head (most recently used side)
        self.tail = Node()  # dummy tail (least recently used side)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self._add_to_front(node)
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
```
All ops O(1) time, O(capacity) space. **Pattern:** hashmap for O(1) lookup + doubly linked list for O(1) reordering — this combination is the answer to most "design a cache/structure with O(1) ops" questions.

---

**Problem 198: Insert Delete GetRandom O(1)**
```python
import random

class RandomizedSet:
    def __init__(self):
        self.vals = []
        self.idx_map = {}

    def insert(self, val):
        if val in self.idx_map: return False
        self.idx_map[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val):
        if val not in self.idx_map: return False
        idx = self.idx_map[val]
        last = self.vals[-1]
        self.vals[idx] = last
        self.idx_map[last] = idx
        self.vals.pop()
        del self.idx_map[val]
        return True

    def get_random(self):
        return random.choice(self.vals)
```
All ops O(1). **Pattern:** array for O(1) random access, hashmap tracks each value's index — deletion swaps with the last element to avoid shifting.

### 14.3 Quick-Fire List
199. LFU Cache — hashmap + hashmap-of-doubly-linked-lists (one per frequency count)
200. Design Twitter — hashmap of user->tweets + hashmap of user->following + heap-merge for feed
201. Design Hit Counter — deque of timestamps, evict outside the time window
202. Time Based Key-Value Store — hashmap of key -> sorted list of (timestamp, value), binary search

---
