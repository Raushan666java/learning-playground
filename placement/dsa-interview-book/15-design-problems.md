## Chapter 14: Design Problems

### 14.1 Theory

Design problems test whether you can combine data structures to hit specific complexity targets. The near-universal answer is **hashmap + [supporting structure]** — doubly linked list for LRU ordering, two heaps for streaming median, array + hashmap for O(1) random access with deletion.

**The Design Interview Method (4-step framework):**

1. **Requirements & Clarifications:**
   - What operations are needed? What are their expected time complexities?
   - What are the constraints? (capacity, number of users, frequency of operations)
   - Is the system single-threaded or concurrent?

2. **API Definition:**
   - Define each method signature clearly: name, parameters, return types.
   - State the time/space complexity target for each method before coding.

3. **Data Structure Design:**
   - Choose the core structures. The most common patterns:
     - O(1) lookup + O(1) reordering = hashmap + doubly linked list (LRU/LFU)
     - O(1) insert/delete/getRandom = hashmap + dynamic array (RandomizedSet)
     - O(1) min/max + O(1) push/pop = two stacks or monotonic stack (Min Stack)
     - Streaming median = max-heap + min-heap balanced

4. **Edge Cases & Trade-offs:**
   - What happens at capacity? (eviction policy)
   - What happens on duplicate inserts? (update vs reject)
   - Thread safety? (not usually tested, but worth mentioning)

**Company signal:** LRU Cache is asked at nearly every product company at some point in the interview loop — know both the `OrderedDict` shortcut AND the hand-rolled doubly-linked-list version (interviewers often explicitly ask for the latter to test real understanding).

### 14.2 Full Solutions

**Problem 200: LRU Cache (hand-rolled — the version interviewers actually want)**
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
All ops O(1) time, O(capacity) space. **Pattern:** hashmap for O(1) lookup + doubly linked list for O(1) reordering. The dummy head/tail nodes eliminate edge cases for empty list operations. Every get/put moves the node to the front (most recently used).

---

**Problem 201: LFU Cache (Least Frequently Used)**
```python
from collections import defaultdict

class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.freq = 1
        self.prev = self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def pop_tail(self):
        if self.size == 0:
            return None
        tail = self.tail.prev
        self._remove(tail)
        return tail

class LFUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.key_to_node = {}
        self.freq_to_list = defaultdict(DoublyLinkedList)
        self.min_freq = 0

    def _update(self, node):
        freq = node.freq
        self.freq_to_list[freq]._remove(node)
        if self.freq_to_list[self.min_freq].size == 0 and freq == self.min_freq:
            self.min_freq += 1
        node.freq += 1
        self.freq_to_list[node.freq]._add_to_front(node)

    def get(self, key):
        if key not in self.key_to_node:
            return -1
        node = self.key_to_node[key]
        self._update(node)
        return node.val

    def put(self, key, value):
        if self.capacity == 0:
            return
        if key in self.key_to_node:
            node = self.key_to_node[key]
            node.val = value
            self._update(node)
            return
        if len(self.key_to_node) >= self.capacity:
            lfu_list = self.freq_to_list[self.min_freq]
            lru = lfu_list.pop_tail()
            if lru:
                del self.key_to_node[lru.key]
        node = Node(key, value)
        self.key_to_node[key] = node
        self.freq_to_list[1]._add_to_front(node)
        self.min_freq = 1
```
All ops O(1) time, O(capacity) space. **Pattern:** hashmap of key->node + hashmap of frequency->doubly linked list + track minimum frequency. On eviction, remove the LRU node from the min-frequency list.

---

**Problem 202: Min Stack**
```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []  # tracks running minimums

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()
        return val

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return self.min_stack[-1]
```
All ops O(1) time, O(n) space. **Pattern:** auxiliary stack tracks minimums. Only push to min_stack when the new value is <= current minimum (use <= to handle duplicates). Pop from min_stack only when the popped value equals the current minimum.

---

**Problem 203: Insert Delete GetRandom O(1)**
```python
import random

class RandomizedSet:
    def __init__(self):
        self.vals = []
        self.idx_map = {}

    def insert(self, val):
        if val in self.idx_map:
            return False
        self.idx_map[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val):
        if val not in self.idx_map:
            return False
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
All ops O(1) average, O(n) space. **Pattern:** array for O(1) random access, hashmap tracks each value's index. Deletion swaps with the last element to avoid shifting — this is the key insight that makes remove O(1).

---

**Problem 204: Design Twitter (simplified feed)**
```python
from collections import defaultdict
import heapq
import time

class Twitter:
    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.counter = 0

    def post_tweet(self, user_id, tweet_id):
        self.tweets[user_id].append((self.counter, tweet_id))
        self.counter += 1

    def get_news_feed(self, user_id):
        candidates = list(self.follows[user_id]) + [user_id]
        all_tweets = []
        for uid in candidates:
            all_tweets.extend(self.tweets[uid])
        all_tweets.sort(key=lambda x: x[0], reverse=True)
        return [tid for _, tid in all_tweets[:10]]

    def follow(self, follower_id, followee_id):
        self.follows[follower_id].add(followee_id)

    def unfollow(self, follower_id, followee_id):
        self.follows[follower_id].discard(followee_id)
```
Post O(1), Get News Feed O(n log n) where n = total tweets from followees, Follow/Unfollow O(1). **Pattern:** store tweets per user with decreasing timestamps, merge by timestamp for feed. For production systems, use a k-way merge with a heap instead of sorting all tweets.

---

**Problem 205: Design Browser History**
```python
class BrowserHistory:
    def __init__(self, homepage):
        self.history = [homepage]
        self.cur = 0

    def visit(self, url):
        self.history = self.history[:self.cur + 1]
        self.history.append(url)
        self.cur += 1

    def back(self, steps):
        self.cur = max(0, self.cur - steps)
        return self.history[self.cur]

    def forward(self, steps):
        self.cur = min(len(self.history) - 1, self.cur + steps)
        return self.history[self.cur]
```
Visit O(1) amortized, Back/Forward O(1). **Pattern:** array as a stack with a cursor. Visit truncates the forward history. Back/Forward moves the cursor. This is simpler than doubly linked list and equally efficient.

---

**Problem 206: Max Stack**
```python
class MaxStack:
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, val):
        self.stack.append(val)
        max_val = max(val, self.max_stack[-1] if self.max_stack else val)
        self.max_stack.append(max_val)

    def pop(self):
        self.max_stack.pop()
        return self.stack.pop()

    def top(self):
        return self.stack[-1]

    def peek_max(self):
        return self.max_stack[-1]

    def pop_max(self):
        max_val = self.peek_max()
        buffer = []
        while self.top() != max_val:
            buffer.append(self.pop())
        self.pop()
        for val in reversed(buffer):
            self.push(val)
        return max_val
```
Push/Pop/Top/PeekMax O(1), PopMax O(n). **Pattern:** auxiliary stack for running maximum. PopMax requires temporarily removing elements above the max, then restoring them — unavoidable without a more complex structure.

### 14.3 Quick-Fire List
207. Design HashMap — array of buckets with linked lists for collision handling, or just use Python dict
208. Design Hit Counter — deque of timestamps, evict outside the 5-minute window
209. Time Based Key-Value Store — hashmap of key -> sorted list of (timestamp, value), binary search
2010. Min Queue — two stacks approach (amortized O(1) for all ops)
211. Snake Game — deque for snake body + set for O(1) collision check
212. LFU Cache (OrderedDict shortcut version) — if interviewer allows, `OrderedDict` with frequency tracking
213. Snapshot Array — list of binary-searchable (version, value) pairs per index
214. My Calendar I/II/III — interval tree or brute-force list of non-overlapping intervals
215. Peeking Iterator — store the next element in a buffer
216. Iterator for Combination — use a bitmask or recursive generator

---

### 14.4 Edge Cases

- **LRU Cache capacity 0:** should handle gracefully (no-op for put, return -1 for get). Check capacity before operations.
- **LRU/LFU duplicate keys:** put(key, value) on an existing key should UPDATE the value and refresh the recency/frequency, not add a duplicate.
- **Min Stack with duplicate minimums:** pushing 5, 3, 3 — min_stack should have [5, 3, 3]. Popping one 3 doesn't remove the minimum.
- **RandomizedSet remove when element doesn't exist:** return False, don't modify anything. The hashmap check is O(1).
- **RandomizedSet remove the last element:** the swap-and-pop still works, but handle the case where idx == len(vals) - 1 (no swap needed, just pop).
- **Twitter post by new user:** should create the user's tweet list automatically (defaultdict handles this).
- **Browser History visit after back:** should clear forward history. Truncating the array handles this.
- **Very large capacity in LRU:** the doubly linked list and hashmap should handle 10^5 operations efficiently.

### 14.5 Common Mistakes

1. **LRU: not storing the key in the node.** When evicting from the tail, you need to delete from the hashmap too. Without storing the key in the node, you can't identify which key to remove.
2. **LRU: adding to front after remove in put.** If the key exists, remove FIRST, then add to front. Reversing the order corrupts the list pointers.
3. **Min Stack: using `<=` not `<` for min_stack push.** With duplicates (push 3, push 3), you need both 3s in min_stack. Using `<` loses the second one.
4. **RandomizedSet: forgetting the idx_map update.** After swapping with the last element, update the last element's index in the hashmap. Forgetting this breaks future removes.
5. **LFU: not tracking min_freq.** Without tracking the minimum frequency, you can't identify which frequency's list to evict from.
6. **Design Twitter: sorting all tweets.** For a real system, use a k-way merge with a heap of size K (number of followees), not sort all tweets. Mention this optimization.
7. **Browser History: not truncating on visit.** If you visit after going back, the forward history must be cleared. `history[:cur+1]` does this.
8. **Not discussing complexity upfront.** Design problems are about hitting complexity targets. State "all operations are O(1)" before coding — this guides your data structure choices.

### 14.6 Mock Interview Tips for Design Problems

- **State the API before writing any code.** "I need four methods: get(key), put(key, value), and their complexity targets are O(1)." This shows structured thinking.
- **Name your data structures explicitly.** "I'll use a hashmap for O(1) lookup and a doubly linked list for O(1) reordering." The interviewer should be able to predict your solution from this statement alone.
- **Draw the structure before coding.** Sketch the doubly linked list with dummy head/tail, or draw the hashmap-to-array mapping. Visual clarity prevents pointer errors.
- **Discuss trade-offs.** "I could use an OrderedDict which is simpler, but the interviewer asked for the hand-rolled version to test my understanding of the underlying data structure."
- **Mention thread safety if relevant.** "In a concurrent system, I'd need locks on the hashmap and linked list operations." This signals production awareness.
- **Test with capacity = 1.** This is the trickiest edge case for LRU/LFU — the cache has one slot, so every put evicts the previous entry.
- **Explain eviction policy clearly.** "When the cache is full, I remove the tail node (least recently used) and delete it from the hashmap." Being explicit about eviction shows you understand the full lifecycle.
- **For follow-up questions,** be ready to discuss: "How would you make this thread-safe?" (add locks or use ConcurrentHashMap), "What if keys have TTL?" (add expiration timestamps), "How would you scale to millions of entries?" (sharding by key hash).

### 14.7 Design Pattern Catalog

| Pattern | Data Structure | Time Complexity | Example |
|---|---|---|---|
| O(1) lookup + O(1) reorder | HashMap + Doubly Linked List | All ops O(1) | LRU Cache |
| O(1) insert/delete/getRandom | HashMap + Dynamic Array | All ops O(1) avg | RandomizedSet |
| O(1) min/max + O(1) push/pop | Two Stacks or Monotonic Stack | All ops O(1) | Min Stack |
| Streaming median | Max-Heap + Min-Heap | Insert O(log n), Median O(1) | Median Finder |
| Frequency-based eviction | HashMap + HashMap of DLLs | All ops O(1) | LFU Cache |
| Time-based lookup | HashMap + Sorted List + Binary Search | Insert O(1), Query O(log n) | Time KV Store |
| Random access + O(1) delete | HashMap + Array (swap with last) | All ops O(1) avg | RandomizedSet |
| Iterator pattern | Stack of iterators | hasNext O(1), next O(1) amortized | Flatten Nested Iterator |

**The universal design question formula:**
1. "What operations do I need?" -> determines API.
2. "What are the time complexity targets?" -> determines data structures.
3. "What are the space constraints?" -> determines trade-offs.
4. "What are the edge cases?" -> determines implementation details.

### 14.8 Common Design Interview Variants

**LRU Cache variants:**
- LFU Cache: add frequency tracking (hashmap of frequency -> DLL).
- LRU with TTL: add expiration timestamps, lazy eviction on access.
- Distributed LRU: consistent hashing across multiple cache nodes.

**Stack variants:**
- Min Stack: auxiliary stack for minimums.
- Max Stack: auxiliary stack for maximums + popMax support.
- Stack with O(1) getMin, getMax, and popMax: use two stacks with lazy deletion.

**Array variants:**
- RandomizedSet: HashMap + Array with swap-and-pop.
- RandomizedCollection: same but allows duplicates (value -> set of indices).
- Snapshot Array: binary search over (version, value) pairs per index.

**Streaming variants:**
- Moving Average: deque of fixed size, O(1) per add.
- Sliding Window Maximum: monotonic deque, O(1) amortized per element.
- Data Stream Median: two heaps balanced by size.
