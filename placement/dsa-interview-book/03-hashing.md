## Chapter 2: Hashing

### 2.1 Theory
Hashing trades space for O(1) average lookup/insert time. It's the single highest-leverage technique for converting an O(n²) brute force into O(n) — recognize "have I seen this before," "count frequency," or "group by derived key" and reach for a hashmap/set immediately.

**Company signal:** Universal — every company, every level. Amazon and Meta especially favor hashmap + another structure (hashmap + doubly linked list = LRU Cache; hashmap + heap = Top K).

### 2.2 Full Solutions

**Problem 36: Contains Duplicate**
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))
```
Time O(n), Space O(n).

---

**Problem 37: Top K Frequent Elements**
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)
```
Time O(n log k), Space O(n). **Pattern:** frequency count + heap selection.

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
Time O(n), Space O(n). **Pattern:** hash set + only expand from true sequence starts — this is what makes it O(n) instead of O(n log n) with sorting.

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
Time O(n), Space O(1) (bounded alphabet).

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
Time O(n²), Space O(n²). **Pattern:** split into two halves, hashmap the first half's sums.

### 2.3 Quick-Fire List
41. Word Pattern — bijective hashmap, same trick as Isomorphic Strings
42. Ransom Note — Counter subtraction / frequency check
43. Find All Duplicates in an Array — mark visited using sign-flipping in place (O(1) space trick)
44. Brick Wall — hashmap of cumulative gap positions per row, find max frequency

---
