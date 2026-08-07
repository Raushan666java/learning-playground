## Chapter 7: Heaps / Priority Queues

### 7.1 Theory
Reach for a heap whenever you see "top K," "kth largest/smallest," "merge sorted things," or "process by priority/schedule." Python's `heapq` is a **min-heap only** — for max-heap behavior, negate values on push/pop.

**Company signal:** "Top K" and "Kth largest" variants are extremely common Medium-tier questions, especially at Amazon (their scheduling/logistics domain naturally produces priority-queue-shaped problems) and Bloomberg/finance-adjacent companies.

### 7.2 Full Solutions

**Problem 101: Kth Largest Element in an Array**
```python
import heapq

def find_kth_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return heap[0]
```
Time O(n log k), Space O(k). **Pattern:** maintain a min-heap of size k — its top is always the kth largest so far.

---

**Problem 102: Find Median from Data Stream**
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (negated) — lower half
        self.large = []  # min-heap — upper half

    def add_num(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```
add O(log n), find O(1). **Pattern:** two balanced heaps split the data at the median boundary.

---

**Problem 103: Task Scheduler**
```python
from collections import Counter
import heapq

def least_interval(tasks, n):
    counts = Counter(tasks)
    heap = [-c for c in counts.values()]
    heapq.heapify(heap)
    time = 0
    queue = []  # (available_time, count)
    while heap or queue:
        time += 1
        if heap:
            count = 1 + heapq.heappop(heap)
            if count < 0:
                queue.append((time + n, count))
        if queue and queue[0][0] == time:
            heapq.heappush(heap, queue.pop(0)[1])
    return time
```
Time O(n log 26) effectively O(n), Space O(1). **Pattern:** always run the most frequent remaining task, cooldown-track with a secondary queue.

---

**Problem 104: Merge K Sorted Lists** — see Chapter 3, Problem 47 (heap-based, cross-referenced since it's both a linked-list AND heap problem).

### 7.3 Quick-Fire List
105. Top K Frequent Elements — Counter + heapq.nlargest
106. K Closest Points to Origin — max-heap of size k by distance
107. Reorganize String — greedy with max-heap of character counts
108. Kth Smallest Element in a Sorted Matrix — min-heap seeded with first row/col, or binary search on value
109. Ugly Number II — min-heap generating next candidates ×2,×3,×5
110. IPO / Maximize Capital — min-heap by capital requirement + max-heap by profit among affordable projects
111. Meeting Rooms II — min-heap of end times, reuse or add a room
112. Design Twitter — max-heap merge of each followee's recent tweets

---
