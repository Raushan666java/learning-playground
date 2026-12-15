## Chapter 7: Heaps / Priority Queues

### 7.1 Theory

Reach for a heap whenever you see "top K," "kth largest/smallest," "merge sorted things," or "process by priority/schedule." Python's `heapq` is a **min-heap only** — for max-heap behavior, negate values on push/pop.

**Company signal:** "Top K" and "Kth largest" variants are extremely common Medium-tier questions, especially at Amazon (their scheduling/logistics domain naturally produces priority-queue-shaped problems) and Bloomberg/finance-adjacent companies.

### 7.1.1 Min-Heap vs Max-Heap

**A heap is a complete binary tree with the heap property:** a parent is always ≤ (min-heap) or ≥ (max-heap) its children.

- **Min-heap:** the smallest element is at the root; `peek` gives min in O(1). Python's `heapq` IS a min-heap.
- **Max-heap:** the largest is at the root. Python has no built-in max-heap → **negate values** on push/pop to simulate it.

**Core ops (with heapq):**
- `heapq.heapify(list)` — turn a list into a heap in O(n)
- `heapq.heappush(heap, x)` — O(log n)
- `heapq.heappop(heap)` — pop the min, O(log n)
- `heap[0]` — peek the min without popping, O(1)
- `heapq.heappushpop(heap, x)` — push then pop min, O(log n)
- `heapq.heapreplace(heap, x)` — pop min then push, O(log n)
- `heapq.nlargest(k, iterable, key=...)` / `nsmallest` — O(n log k)

### 7.1.2 Heapify and complexity facts

- **`heapify` is O(n), not O(n log n)** — a nice fact to drop in interviews; it builds the heap bottom-up.
- Inserting n elements one-by-one is O(n log n); building once then popping is the efficient path.
- Space is O(k) when you keep a size-k heap (the top-k pattern).

### 7.1.3 When heap vs sort vs quickselect

For "kth largest" / "top K," you have three main tools:

| Approach | Time | Space | Best when |
|----------|------|-------|-----------|
| **Sort** | O(n log n) | O(1)/O(n) | k is large (close to n), need full ordering |
| **Heap of size k** | O(n log k) | O(k) | k << n (typical "top 10"), stream/online data |
| **Quickselect** (Hoare) | O(n) average / O(n²) worst | O(1) | kth element only, no full ordering, offline data |

**Rule of thumb:** if you can sort and it's fine, sort. If k is small and you want O(n log k), use a heap. If you only need the kth value (not the top-k list) and want O(n) average, use quickselect (Hoare's selection, the partition-based approach).

### 7.1.4 The "top K" min-heap-of-size-k trick

To find the **k largest** elements:
1. Start a min-heap with the first k elements (`heapify`)
2. For each remaining element, if it's bigger than the heap root, `heapreplace` it in
3. At the end, the heap holds the k largest; the root is the kth largest

Why a min-heap (not max)? Because the root of a size-k min-heap is the current **kth largest** — the smallest of the k candidates — and you evict exactly when something bigger arrives. This keeps ONLY the k largest in memory (O(k) space), ideal for streaming.

### 7.1.5 Two-heap median pattern

To get the median of a running stream:
- Keep a **max-heap** for the lower half (`small`) and a **min-heap** for the upper half (`large`)
- Maintain the invariant that `large` is never bigger than `small` by more than 1
- The median is derived from the roots of both heaps

This is the classic "Find Median from Data Stream" design (Problem 102) and powers many "online" / "streaming" problems.

### 7.2 Templates

```python
import heapq

# Min-heap usage (natural in Python)
heap = [3, 1, 4, 1, 5]
heapq.heapify(heap)          # O(n)
heapq.heappush(heap, 2)      # O(log n)
min_val = heapq.heappop(heap)  # O(log n)
top = heap[0]                # peek min, O(1)

# Max-heap simulation via negation
def push_max(heap, x):
    heapq.heappush(heap, -x)

def pop_max(heap):
    return -heapq.heappop(heap)

# Top-k largest via min-heap of size k
def top_k_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return sorted(heap, reverse=True)  # top k in order
```

### 7.3 Full Solutions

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
Time O(n log k), Space O(k). **Pattern:** maintain a min-heap of size k — its top is always the kth largest so far. Only works because the heap root is the smallest of the current k candidates, and we evict precisely when a larger value shows up.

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
add O(log n), find O(1). **Pattern:** two balanced heaps split the data at the median boundary. The push-to-small-then-rebalance dance guarantees every `small` value ≤ every `large` value, and sizes differ by at most 1.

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
Time O(n log 26) effectively O(n), Space O(1). **Pattern:** always run the most frequent remaining task, cooldown-track with a secondary queue. The negation makes heapq act as a max-heap of task frequencies.

---

**Problem 104: Merge K Sorted Lists** — see Chapter 3, Problem 47 (heap-based, cross-referenced since it's both a linked-list AND heap problem).

---

**Problem 105: Top K Frequent Elements**
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    heap = []
    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for _, num in heap]
```
Time O(n log k), Space O(n). **Pattern:** hashmap for frequency + a min-heap of size k holding the k most frequent. Pushing `(freq, num)` ensures heap comparison is by freq first (then num as a tiebreaker for ints). Popping when size exceeds k keeps only the top k.

---

**Problem 106: K Closest Points to Origin**
```python
import heapq
import math

def k_closest(points, k):
    heap = []  # max-heap by squared distance (negate), size k
    for x, y in points:
        dist_sq = x * x + y * y
        heapq.heappush(heap, (-dist_sq, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]
```
Time O(n log k), Space O(k). **Pattern:** max-heap of size k by (negated) distance — we want to KEEP the k SMALLEST, so we evict the largest (which appears at the root of the max-heap). Using squared distance avoids the expensive `sqrt`.

---

**Problem 108: Kth Smallest Element in a Sorted Matrix**
```python
import heapq

def kth_smallest(matrix, k):
    n = len(matrix)
    heap = [(matrix[i][0], i, 0) for i in range(min(n, k))]
    heapq.heapify(heap)
    count = 0
    val = None
    while heap:
        val, row, col = heapq.heappop(heap)
        count += 1
        if count == k:
            return val
        if col + 1 < n:
            heapq.heappush(heap, (matrix[row][col + 1], row, col + 1))
    return val
```
Time O(k log n), Space O(n). **Pattern:** min-heap seeded with the first column's elements — each pop of the current min pushes that row's next element. The heap always holds the next smallest candidate across all rows. (Chapter 5's Problem 78 gives a binary-search-on-value alternative that is O(n log range) — mention both.)

---

**Extra A: Sliding Window Maximum (heap + lazy deletion)** — cross-referenced from Chapter 4, Problem 62. The canonical O(n) solution there uses a monotonic deque (strictly better). A heap version is a valid fallback that trades time for simpler reasoning:

```python
import heapq

def max_sliding_window(nums, k):
    heap = [(-nums[i], i) for i in range(k)]
    heapq.heapify(heap)
    result = [-heap[0][0]]
    for i in range(k, len(nums)):
        heapq.heappush(heap, (-nums[i], i))
        while heap[0][1] <= i - k:  # evict indices fallen out of the window
            heapq.heappop(heap)
        result.append(-heap[0][0])
    return result
```
Time O(n log n), Space O(n). **Pattern:** max-heap with **lazy deletion** — a stale max (its index < window start) is popped only when it's at the top. The heap keeps all candidated; expired ones are popped lazily on top.

---

**Extra B: Quickselect for Kth Largest (Hoare's selection)**

Quickselect partitions the array around a pivot, then recurses only into the side containing the kth index — giving O(n) average time and O(1) extra space. It's the "no heap, no full sort" option. Because implementing partition correctly under interview pressure is error-prone, I recommend the k-size heap when k is small and the full sort when k is large; only use quickselect when asked to reach O(n) average. A clean variant:

```python
import random

def find_kth_largest(nums, k):
    target = len(nums) - k  # index of kth largest in sorted order

    def partition(lo, hi):
        pivot_idx = random.randint(lo, hi)
        nums[hi], nums[pivot_idx] = nums[pivot_idx], nums[hi]
        pivot = nums[hi]
        i = lo
        for j in range(lo, hi):
            if nums[j] <= pivot:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        nums[i], nums[hi] = nums[hi], nums[i]
        return i

    lo, hi = 0, len(nums) - 1
    while lo < hi:
        p = partition(lo, hi)
        if p == target:
            return nums[p]
        elif p < target:
            lo = p + 1
        else:
            hi = p - 1
    return nums[lo]
```
Time O(n) average / O(n²) worst, Space O(1). **Pattern:** Hoare's selection — partition and recurse only into the relevant side. This is the O(n)-average alternative to the O(n log k) heap for "kth largest" when you don't also need the sorted top-k list.

---

### 7.4 Edge Cases & Pitfalls

**Edge cases to always check:**
- **k = 1 / k = n** — heap of size 1 returns min/max; size n = full sort scenario.
- **k > n** — clamp k to n (don't slice past the array end).
- **Duplicates** — heaps handle duplicates fine; both equal candidates coexist (this is why tie values don't break heap logic, but be careful in "type" problems).
- **Empty input** — return [] / 0 / None as specified; don't heapify an empty slice.
- **Nested tuple comparison** — `heapq` compares tuples element-by-element; if a tie occurs, it compares the NEXT field. When pushing `(freq, num)`, a tie in freq compares `num`. If you push raw objects, heapq can't compare them (TypeError) — always push comparable tuples with a unique tiebreaker.
- **Negation overflow** — simulating a max-heap with `-x` is fine in Python (unbounded ints) but mention you'd use a comparator in other languages.

**Common pitfalls:**
- **Forgetting heapq is a min-heap** — writing `heappop` expecting the max gives the wrong answer. Negate for max-heap behavior.
- **Not using `heapreplace`/`heappushpop`** in the top-k loop — pushing then popping is slower than `heapreplace` (which avoids a redundant pop+push); for correctness both work, but use the efficient primitive.
- **Slicing beyond `nums[:k]` when k > len** — guard k.
- **Assuming the top-k heap root is the answer in max-heap mode** — for k SMALLEST, you keep a max-heap and the root is the LARGEST of the k smallest (evict on anything smaller than the root). For k LARGEST, you keep a min-heap. Mixing these up is the #1 error.
- **Lazy-deletion heap for sliding window** — forgetting to pop stale (out-of-window) indices before reading the top gives an expired maximum. Always evict by index first.
- **Two-heap median balance** — if you don't rebalance after each insert, `find_median` reads off the wrong halves; the pushthen-pop + size-check is non-negotiable.
- **Duplicates in "top k distinct" problems** — Counter collapses duplicates by design, but if the problem wants k distinct ELEMENTS it's fine; if it wants positions you need a different approach.

### 7.5 Mock Drill

**Mock interview sequence (aim 8-12 min each):**
1. Kth Largest (heap of size k) → then the quickselect alternative
2. Top K Frequent (hashmap + heap)
3. K Closest Points (max-heap of size k)
4. Find Median from Data Stream (two heaps) — talk through the balance invariant

**Mock interview questions to answer out loud:**
- "Why a min-heap of size k for the kth largest?" — the root of a size-k min-heap is the kth largest: the smallest of the current k largest candidates; evict when a bigger value arrives.
- "When heap vs sort vs quickselect?" — sort for full order, heap when k small / streaming, quickselect when only the kth value needed and O(n) average desired.
- "How do you simulate a max-heap in Python?" — negate values on push/pop.
- "Why does Top K Frequent use a min-heap?" — I keep size k and evict the least-frequent (the root), so the heap holds the k most frequent.

**Self-test tip:** before submitting any top-k, run k=1 and k=n mentally — both are degenerate cases that reveal off-by-one in the heap size.

### 7.6 Chapter Quiz

**1. Python's heapq is what kind of heap?**
(a) Max-heap
(b) Min-heap
(c) Either, configurable
(d) Fibonacci heap

**Answer: b**

**2. To find the k LARGEST elements with a heap of size k, which heap memory do you keep?**
(a) A max-heap of size k
(b) A min-heap of size k
(c) Two heaps
(d) A sorted list

**Answer: b**

**3. `heapq.heapify` on a list runs in:**
(a) O(n log n)
(b) O(n)
(c) O(log n)
(d) O(n²)

**Answer: b**

**4. In Find Median from Data Stream, what invariant must hold between the two heaps?**
(a) They're equal in size always
(b) `large` is never bigger than `small` by more than 1, and all `small` values ≤ all `large`
(c) Both are max-heaps
(d) No invariant needed

**Answer: b**

**5. When pushing tuples into heapq, why include a unique tiebreaker field?**
(a) For style
(b) heapq compares tuples element-wise; equal leading values force comparison of the next field, and non-comparable objects crash
(c) It's required by Python
(d) To save memory

**Answer: b**

### 7.7 Exercises

1. Implement Kth Largest with a max-heap of size (n - k + 1) instead of a min-heap of size k; compare the complexity when k is close to n.

2. Solve "Reorganize String" using a max-heap of character counts (greedy: always place the next most frequent distinct char).

3. Solve "Ugly Number II" with a min-heap generating next candidates ×2, ×3, ×5 (and dedupe).

4. Implement the quickselect from Problem 109 and time it vs the heap approach on a 1M-element array.

5. Solve "Meeting Rooms II" using a min-heap of end times (reuse a room if free, else add one).

6. Solve "IPO / Maximize Capital": min-heap by capital requirement + max-heap by profit among affordable projects.

### 7.8 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

- **Kth Largest Element in a Stream** — maintain a size-k min-heap, add yields the root (see the 7.8.2 walkthrough below)
- **Reorganize String** — max-heap of char counts, never stack same char twice
- **K Closest Points to Origin** — max-heap of size k by distance (Full Solution 106 above)
- **Top K Frequent Elements** — hashmap + min-heap of size k (Full Solution 105 above)
- **Ugly Number II** — min-heap generating next candidates ×2, ×3, ×5, dedupe (cross-ref to a DP/pointers variant)
- **IPO / Maximize Capital** — min-heap by capital + max-heap by profit among affordable projects
- **Meeting Rooms II** — min-heap of end times, reuse or add a room
- **Design Twitter** — max-heap merge of each followee's recent tweets
- **Find Median from Data Stream** — two balanced heaps (Full Solution 102 above)
- **Kth Smallest in a Sorted Matrix** — min-heap from first row/col, or binary search on value (Extra variant of Problem 108)
- **Sliding Window Maximum** — max-heap with lazy deletion, or monotonic deque (Extra A above)

### 7.8.1 Worked Example: The Top-K Logic Traced By Hand

Let's trace `find_kth_largest([3,2,1,5,6,4], k=3)` (Problem 101) to make the min-heap-of-size-k crystal clear.

- **First k = 3** elements: `heap = [3,2,1]`, `heapify` → `[1,3,2]` (root=1 is the smallest).
- **Next element 5:** `5 > heap[0]=1`, so `heapreplace` → pop 1, push 5 → heap `[2,5,3]`. The root `2` is now the kth largest SO FAR.
- **Next element 6:** `6 > heap[0]=2`, replace → pop 2, push 6 → heap `[3,6,5]`.
- **Next element 4:** `4 > heap[0]=3`, replace → pop 3, push 4 → heap `[4,6,5]`.

Final root `4` is the 3rd largest of `[3,2,1,5,6,4]` = `[6,5,4]`. Notice the heap never held more than 3 elements and always kept the 3 largest seen — exactly the O(k) memory promise.

**Why the min-heap, not max?** If we kept a max-heap of size 3, its root would be the largest, and we'd have no way to know which element to evict when a bigger value arrives (we'd evict the biggest, which is wrong). The min-heap root is precisely the "smallest of the top k" — the correct eviction target.

**Contrast with "k smallest"** (K Closest, Problem 106): there we keep a **max-heap** of size k, because the root is the largest of the k smallest, which is exactly what we evict when a smaller value arrives. Getting this polarity right is the single most common heap interview mistake.

### 7.8.2 When the Stream Never Ends — Kth Largest in a Stream

A direct real-world feed of this pattern: a stream where you `add(val)` repeatedly and need the kth largest at any moment.

```python
import heapq

class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
```
add O(log k), init O(n log k). **Pattern:** same size-k min-heap kept trimmed to k on every add. The root is always the kth largest of everything added. This is the "stream/kth largest" design question — a direct, must-know variation of the top-k lecture.

### 7.9 Summary

- Heaps give O(log n) insert/delete-min/max and O(1) peek. Python's `heapq` is a min-heap; negate for max-heap.
- Top-k patterns: **min-heap of size k** for k largest, **max-heap of size k** for k smallest — the root is always "what to evict."
- Compare sort (O(n log n)) vs heap (O(n log k)) vs quickselect (O(n) avg) — pick based on k, streaming need, and whether you need the ordered list.
- Two-heap median and heap+lazy-deletion are the two "composite" patterns that show up in design and streaming problems.
- Heaps can't compare arbitrary objects — always push comparable tuples with a unique tiebreaker.

**Practical Takeaways:**
1. "Top K" / "kth largest/smallest" → heap almost always; decide min vs max heap based on whether k is large or small.
2. For streaming/online data → a size-k heap (the whole point is O(k) memory).
3. Use `heapreplace`/`heappushpop`, not separate pop+push, in top-k loops.
4. Know the two-heap median and heap+lazy-deletion as ready-to-adapt composite patterns.

