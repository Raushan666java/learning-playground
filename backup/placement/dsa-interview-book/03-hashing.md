## Chapter 2: Hashing

### 2.1 Theory

Hashing trades space for O(1) average lookup/insert time. It's the single highest-leverage technique for converting an O(n²) brute force into O(n) — recognize "have I seen this before," "count frequency," or "group by derived key" and reach for a hashmap/set immediately.

**Company signal:** Universal — every company, every level. Amazon and Meta especially favor hashmap + another structure (hashmap + doubly linked list = LRU Cache; hashmap + heap = Top K).

### 2.1.1 Hashmap vs Hashset vs Dict (Python specifics)

**Hashset (`set`):**
- Stores only keys, no values — perfect for "have I seen X before?"
- O(1) add, remove, membership check
- Python: `s = set()`, `s.add(x)`, `x in s`, `s.remove(x)`
- Use when you only care about existence, not a related value

**Hashmap / Dictionary (`dict`):**
- Stores key-value pairs — "have I seen X, and what was its index/count?"
- O(1) average get/set/delete
- Python: `d = {}`, `d[key] = value`, `d.get(key, default)`, `key in d`, `d.pop(key)`
- Use when you need to store auxiliary data alongside each key

**DefaultDict (`collections.defaultdict`):**
- Auto-initializes missing keys with a factory — avoids explicit "if key not in dict" checks
- Python: `defaultdict(int)` for counts, `defaultdict(list)` for grouping, `defaultdict(set)`
- Use for counting (frequency) and grouping (anagrams) problems

**OrderedDict (`collections.OrderedDict`):**
- A dict that also remembers insertion order (in modern Python, regular `dict` does too)
- `move_to_end(key)` and `popitem(last=False)` give it LRU-cache superpowers
- Use for LRU Cache design and any "most/least recently used" problem

**When to choose:**
- Existence check only → `set`
- Key → associated value → `dict`
- Counting / grouping → `defaultdict`
- Ordered / cache eviction → `OrderedDict` or a dict + manual ordering

### 2.1.2 Hash Functions

A **hash function** maps an arbitrary-size key to a fixed-size integer (the "hash"). Good hash functions:
- Are **deterministic**: same input always maps to same output
- **Spread uniformly**: different inputs map to different indices with near-uniform probability
- Are **fast** to compute

**For interview problems, you rarely write a hash function manually** — you use the key directly. But understanding what a good hash does helps you appreciate why `dict` gives O(1) average lookups.

### 2.1.3 Collision Handling

When two different keys hash to the same index, that's a **collision**. Python's `dict`/`set` handle collisions automatically, but you should know the two common strategies:

**Chaining (separate chaining):**
- Each bucket stores a linked list (or tree) of the keys that collided there
- On lookup, walk the chain until you find the key
- Worst case: all keys in one chain → O(n) lookup (but average O(1))

**Open addressing (linear/quadratic probing):**
- If a bucket is full, probe nearby empty buckets until one is free
- On lookup, probe until you find the key or an empty slot
- Python's `dict` actually uses a hybrid of open addressing

**Why this matters for interviews:**
- It explains why we say "O(1) **average**" and not "O(1) worst case"
- A hashmap under a bad/pathological hash degenerates to O(n)

### 2.1.4 Load Factor and Resizing

**Load factor = number of occupied buckets / total buckets.**

- When the load factor exceeds a threshold, the table **resizes** (usually doubles) and **rehashes** all existing keys
- This keeps the load factor low, which keeps collision probability low, which keeps lookups O(1) amortized
- Resizing is O(n) but amortized over n inserts → still O(1) amortized per insert
- **Interview relevance:** when you build a hashmap with n elements, the construction is O(n) amortized, and you can state total complexity as O(n)

### 2.1.5 What Makes Hashing the "Right Answer"

Ask yourself these three questions; if any is "yes," reach for a hashmap/set:

1. **"Have I seen this before?"** → set (e.g., Contains Duplicate, Longest Consecutive)
2. **"Does this element pair with an earlier one I remember?"** → dict (e.g., Two Sum, Subarray Sum)
3. **"Can I group things by a derived key?"** → defaultdict (e.g., Group Anagrams, Brick Wall)

### 2.1.6 Hashing + Another Structure (the Power Combo)

Hashing rarely works alone in harder problems — it teams up:

| Combo | Structure | Example |
|-------|-----------|---------|
| hashmap + doubly linked list | LRU Cache (O(1) get/put) | Problem 43 |
| hashmap + heap | Top K Frequent | Problem 37 |
| hashmap + prefix | Subarray Sum Equals K | Problem 9 (Chapter 1) |
| two hashmaps | bijective mapping (Isomorphic) | Problem 39 |

The moment you see "top K" think "hashmap for frequency + heap for selection." See "LRU" think "hashmap for O(1) lookup + doubly linked list (or OrderedDict) for O(1) eviction."

### 2.2 Templates

```python
# Template A: "Count frequency" — most common hashing entry point
from collections import defaultdict, Counter

def count_frequency(items):
    freq = defaultdict(int)
    for item in items:
        freq[item] += 1
    return freq  # freq[x] is the count of x

# Template B: "Have I seen this before?" existential check
def has_seen_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False

# Template C: "Complement / pair lookup" — find the partner of current item
def pair_lookup(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        partner = target - n
        if partner in seen:
            return [seen[partner], i]
        seen[n] = i
    return []

# Template D: "Group by derived key" — anagram / same-shape grouping
def group_by_key(items, key_fn):
    groups = defaultdict(list)
    for item in items:
        groups[key_fn(item)].append(item)
    return list(groups.values())
```

### 2.3 Full Solutions

**Problem 36: Contains Duplicate**
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))
```
Time O(n), Space O(n). **Pattern:** a set answers "seen before?" in O(1). Alternative "Early exit" variant for large inputs (return True the moment a dup is found, doesn't build the full set). Both are O(n).

---

**Problem 37: Top K Frequent Elements**
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)
```
Time O(n log k), Space O(n). **Pattern:** frequency count + heap selection. The heap holds only the top k, so lookup/push is O(log k). Alternative using `sorted(count, key=count.get, reverse=True)[:k]` is O(n log n) — mention the heap version when k << n matters.

---

**Problem 38: Longest Consecutive Sequence**
```python
def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:  # only start counting from sequence beginnings
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best
```
Time O(n), Space O(n). **Pattern:** hash set + only expand from true sequence starts — this is what makes it O(n) instead of O(n log n) with sorting. Every element is visited at most twice (once to check "is start", once inside a while loop from its sequence start).

---

**Problem 39: Isomorphic Strings**
```python
def is_isomorphic(s, t):
    map_st, map_ts = {}, {}
    for a, b in zip(s, t):
        if a in map_st and map_st[a] != b: return False
        if b in map_ts and map_ts[b] != a: return False
        map_st[a] = b
        map_ts[b] = a
    return True
```
Time O(n), Space O(1) (bounded alphabet). **Pattern:** two hashmaps enforcing a bijection — each char in s maps to exactly one char in t AND the reverse. One map alone fails on cases like `s='ab', t='aa'` (a→a then b→a, but a is already mapped).

---

**Problem 40: 4Sum II**
```python
from collections import defaultdict

def four_sum_count(A, B, C, D):
    sums_ab = defaultdict(int)
    for a in A:
        for b in B:
            sums_ab[a + b] += 1
    count = 0
    for c in C:
        for d in D:
            count += sums_ab[-(c + d)]
    return count
```
Time O(n²), Space O(n²). **Pattern:** split into two halves, hashmap the first half's sums. This reduces O(n⁴) brute force to O(n²) — a hallmark "split and hash" technique.

---

**Problem 41: Two Sum Variants**

**Variant 1 — return the two numbers (not indices):**
```python
def two_sum_values(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return [target - n, n]
        seen.add(n)
    return []
```
Time O(n), Space O(n). **Pattern:** set suffices when you don't need indices.

**Variant 2 — two-pointer after sort (when you can modify the array):**
```python
def two_sum_sorted_two_pointer(nums, target):
    nums.sort()
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]
        if s == target: return [nums[l], nums[r]]
        elif s < target: l += 1
        else: r -= 1
    return []
```
Time O(n log n), Space O(1). **Pattern:** sort first, then two pointers. This is the "trade space for time" flip — O(n) space with hashmap vs O(n log n) time with sort.

**Variant 3 — find all pairs (with duplicates):** extend the hashmap to a counter, iterate distinct elements. (The canonical Two Sum on an unsorted array with indices is Problem 1 in Chapter 1.)

---

**Problem 42: Valid Sudoku**
```python
def is_valid_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == '.':
                continue
            box = (r // 3) * 3 + c // 3
            if v in rows[r] or v in cols[c] or v in boxes[box]:
                return False
            rows[r].add(v)
            cols[c].add(v)
            boxes[box].add(v)
    return True
```
Time O(81) = O(1) fixed board, Space O(1). **Pattern:** three sets tracking seen digits per row/col/3x3-box, with box index = (r//3)*3 + c//3. The key insight is that the box index formula maps each cell to one of 9 boxes.

---

**Problem 43: LRU Cache (dict + OrderedDict)**
```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # mark as most recently used
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache[key] = value
            self.cache.move_to_end(key)
        else:
            self.cache[key] = value
            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)  # evict least recently used
```
get O(1), put O(1), Space O(capacity). **Pattern:** `OrderedDict` gives O(1) `move_to_end` and `popitem(last=False)` — the two operations that make LRU trivial in Python. In other languages you'd hand-write a dict keyed by node + a doubly linked list; the OrderedDict is the elegant Python shortcut. Classic design question at Amazon/Meta.

---

**Problem 44: Brick Wall**
```python
from collections import defaultdict

def least_bricks(wall):
    edge_counts = defaultdict(int)
    best = 0
    for row in wall:
        running = 0
        for width in row[:-1]:  # exclude the last brick (right edge)
            running += width
            edge_counts[running] += 1
            best = max(best, edge_counts[running])
    return len(wall) - best
```
Time O(total bricks), Space O(number of edges). **Pattern:** hashmap of cumulative-edge positions → the fewest bricks crossed = total rows minus the max number of rows sharing a common edge. Excluding the right edge (last brick) is the key detail — an edge there means zero bricks crossed, trivially.

---

**Cross-references (already solved in Chapter 1):**
- **Group Anagrams** — see Problem 13 (canonical-form key with `"".join(sorted(s))`)
- **Subarray Sum Equals K** — see Problem 9 (prefix-sum hashmap with `{0: 1}` seed)

### 2.4 Quick-Fire / Pattern-Hint List

These reuse or extend the hashing patterns above — state the approach without re-deriving:

- **Word Pattern** — bijective hashmap, same trick as Isomorphic Strings (Problem 39)
- **Ransom Note** — Counter subtraction / frequency check
- **Find All Duplicates in an Array** — mark visited using sign-flipping in place (O(1) space trick)
- **First Unique Character in a String** — count frequency, then second scan for the first char with count 1
- **Insert Delete GetRandom O(1)** — dict (val→index) + list, swap-with-last on delete
- **Find the Duplicate Number** — value-as-index + marking (or Floyd's cycle)
- **Design a Time-based Key-Value Store** — dict of key → list of (timestamp, value) + binary search
- **Group Anagrams (solve again from memory)** — canonical sort key (Problem 13)
- **Subarray Sum Equals K (solve again from memory)** — prefix-sum hashmap (Problem 9)

### 2.5 Edge Cases & Pitfalls

**Edge cases to always check:**
- Empty input — return 0, False, [] as appropriate
- Single element — short-circuit correctly (e.g., Top K with k=1 on one element)
- All elements identical — does the set become size 1? Does the frequency map behave?
- k larger than the number of distinct elements (Top K) — clamp k
- Negative numbers and zero in arithmetic-hash problems (Subarray Sum, 4Sum II) — running sums can be negative, keys can be zero
- Duplicate handling for "return all pairs" variants — don't double-count
- For Two Sum with sorted two-pointer: does sorting break the index requirement? Only use it when indices don't matter or the array is already sorted

**Common pitfalls:**
- **Not seeding `{0: 1}` in Subarray Sum Equals K** — subarrays starting at index 0 depend on this seed
- **Using a single map for bijection problems** (Isomorphic, Word Pattern) — you MUST maintain both directions or you miss reverse collisions
- **Mutating a dict while iterating** — causes runtime errors; iterate over a copy or collect keys first
- **`defaultdict` returning default for missing keys** — remember it MUTATES the dict when you access a missing key (a common source of subtle bugs in counting)
- **Forgetting `move_to_end` in LRU** — the whole point of LRU is reordering on access, and `get` must update recency too, not just `put`
- **Modifying the array while using it as a hashmap** — once you start sign-flipping or repositioning, you can't trust original values; read carefully before mutating
- **Integer keys vs boolean keys**: `True == 1 == 1.0` in Python and hash the same — a surprising collision source if you mix key types

### 2.6 Mock Drill

**Mock interview sequence (aim 8-12 min each):**
1. Contains Duplicate → then upgrade to "find all duplicates" (O(1) space component)
2. Two Sum → Two Sum with more than one pair
3. Top K Frequent → then "top K, but return them sorted descending"
4. Longest Consecutive → explain why it's O(n) not O(n log n) and what makes set lookup constant-time

**Mock interview questions to answer out loud:**
- "How does Python's dict achieve O(1) lookups?" — hash function + dynamic resizing on load factor threshold + collision handling
- "For LRU cache, why do we need an OrderedDict (or doubly linked list) rather than just a dict?" — because we need O(1) eviction of the least-recently-used, which requires knowing recency order
- "Why not use a plain list for counting frequencies?" — a hashmap gives O(1) get/set instead of O(n) linear scan

**Self-test tip:** before submitting any hashing solution, run a trace with duplicates and with an empty input, and check the seeding (e.g., `{0: 1}`) is present where needed.

### 2.7 Chapter Quiz

**1. Which of these is an O(1) structure for checking existence?**
(a) list
(b) set
(c) two-pointer array
(d) binary search over a list each time

**Answer: b**

**2. Why is it important to seed `{0: 1}` in Subarray Sum Equals K?**
(a) To avoid zero division
(b) Because a subarray starting at index 0 has a prefix sum of 0 before it starts
(c) It prevents integer overflow
(d) To handle negative numbers

**Answer: b**

**3. When do you need TWO hashmaps instead of one?**
(a) Any two-sum problem
(b) Problems requiring a bijection (each char maps uniquely both directions)
(c) Counting frequencies
(d) Grouping anagrams

**Answer: b**

**4. What is the load factor of a hash table?**
(a) The number of buckets
(b) Occupied buckets / total buckets, triggering resizing when high
(c) The hash value of a key
(d) The number of collisions

**Answer: b**

**5. Which collection is best for an LRU cache in Python?**
(a) list
(b) set
(c) OrderedDict
(d) deque

**Answer: c**

### 2.8 Exercises

1. Implement `contains_duplicate` three ways: set, brute force O(n²), and sorted (O(n log n)). Time them on a 1M-element list.

2. Solve "Pair with Given Sum" on a sorted array using binary search instead of a hashmap. When is one strictly better than the other?

3. Identify which of these need a `dict` vs a `set` vs a `defaultdict`:
   - Counting votes
   - Checking if a word's anagram appears twice
   - Finding the first non-repeating character
   - Checking if any two numbers in a sorted list sum to target

4. Manually trace Subarray Sum Equals K on `nums=[1,2,3], k=3`, writing the prefix-sum counts at each step.

5. Re-implement LRU Cache using a plain dict + a list to simulate ordering (O(n) operations), then the OrderedDict version. Compare the complexity.
