## Chapter 5: Binary Search

### 5.1 Theory

Binary search isn't just "search a sorted array" — its real power is the **"search on the answer"** pattern: whenever a problem has a monotonic yes/no condition over a range of possible answers (even if nothing is literally "sorted"), binary search the answer space itself.

**Company signal:** "Search on answer" problems (Koko Eating Bananas, Capacity to Ship Packages) are a favorite Medium-tier question at Google and Amazon — a strong signal of maturity when a candidate recognizes this pattern unprompted.

### 5.1.1 The Invariant

Binary search works on a **monotonic predicate**: a condition `f(x)` that is either all-True-then-all-False or all-False-then-all-True as x increases over the search range.

The trick is to find a predicate that is monotonic in the property you care about. For "search a sorted array for target," the predicate "is arr[mid] < target" is monotonic. For "Koko eating bananas," the predicate "can Koko finish all piles at speed s in h hours" is monotonic in s (faster = easier). Once you have a monotonic predicate, binary search cleanly finds the boundary.

### 5.1.2 Why off-by-one errors happen, and how to avoid them

The classic bug is choosing `lo = mid + 1` vs `lo = mid`, or `<` vs `<=`. The mental model:

- `while lo <= hi` + `hi = mid - 1` / `lo = mid + 1` — **exact-match search** (find a specific element). Terminates when the window is empty; every iteration STRICTLY shrinks.
- `while lo < hi` + `lo = mid + 1` / `hi = mid` — **boundary search** (find the first/last position where a predicate flips). Terminates when lo == hi, which IS the answer. Use `mid = (lo+hi)//2` (lower mid).

**The safest rule:** when you'd set `hi = mid`, use `while lo < hi` with `mid = (lo+hi)//2` (round down); when you'd set `lo = mid`, use `mid = (lo+hi+1)//2` (round up) or add 1 to lo. Rounding wrong causes infinite loops.

### 5.1.3 Three Templates

**Template 1 — Classic exact search (find target):**
- Loop `while lo <= hi`, on match return; else narrow.
- Good for: search sorted array.

**Template 2 — Lower bound (first position where predicate is True):**
- `while lo < hi`, compute `mid = (lo+hi)//2`; if `is_good(mid)` → `hi = mid` else `lo = mid + 1`. Returns the first good index.
- Good for: first occurrence, search-on-answer minimums (Koko, capacity).

**Template 3 — Upper bound (last position where predicate is True / first where False):**
- `while lo < hi`, compute `mid = (lo+hi+1)//2` (round UP to avoid infinite loop); if `is_good(mid)` → `lo = mid` else `hi = mid - 1`. Returns the last good index.
- Good for: last occurrence, finding the maximum feasible answer (Sqrt).

### 5.2 Templates

```python
# Template 1: classic exact search
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1

# Template 2: lower bound / first True / search-on-answer minimum
def search_on_answer_template(lo, hi, is_feasible):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

# Template 3: upper bound / last True (uses round-up mid)
def last_true_template(lo, hi, is_good):
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if is_good(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
```

### 5.3 Full Solutions

**Problem 71: Search in Rotated Sorted Array**
```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target: return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]: hi = mid - 1
            else: lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]: lo = mid + 1
            else: hi = mid - 1
    return -1
```
Time O(log n), Space O(1). **Pattern:** one half is always sorted — determine which, then check if target lies within it. The `nums[lo] <= nums[mid]` test tells you whether the left half is the sorted (unrotated) half.

---

**Problem 72: Find Minimum in Rotated Sorted Array**
```python
def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]: lo = mid + 1
        else: hi = mid
    return nums[lo]
```
Time O(log n), Space O(1). **Pattern:** boundary search — if `nums[mid] > nums[hi]`, the minimum is in the right half (the rotation broke the right side); otherwise the minimum is in `[lo, mid]`. Use lower-mid rounding with `hi = mid` to avoid infinite loops.

---

**Problem 73: Koko Eating Bananas**
```python
import math

def min_eating_speed(piles, h):
    def hours_needed(speed):
        return sum(math.ceil(p / speed) for p in piles)
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(mid) <= h: hi = mid
        else: lo = mid + 1
    return lo
```
Time O(n log(max(piles))), Space O(1). **Pattern:** search on answer — feasibility (`hours_needed(speed) <= h`) is monotonic in speed; find the minimum feasible speed via lower-bound template. This is the archetype for "Capacity to Ship," "Split Array Largest Sum," etc.

---

**Problem 74: Median of Two Sorted Arrays**
```python
def find_median_sorted_arrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        left1 = nums1[i-1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j-1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')
        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2 == 0:
                return (max(left1, left2) + min(right1, right2)) / 2
            return max(left1, left2)
        elif left1 > right2:
            hi = i - 1
        else:
            lo = i + 1
```
Time O(log(min(m,n))), Space O(1). **Pattern:** binary search the partition point of the smaller array — classic Hard-tier problem, know the setup even if you can't derive it live under pressure the first time.

---

**Problem 75: Search a 2D Matrix (sorted rows + rows sorted overall)**
```python
def search_matrix(matrix, target):
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // n][mid % n]
        if val == target: return True
        elif val < target: lo = mid + 1
        else: hi = mid - 1
    return False
```
Time O(log(m·n)), Space O(1). **Pattern:** treat the 2D grid as a flattened 1D sorted array; index math `row = mid // n`, `col = mid % n` converts a 1D index back to 2D. Only valid because both dimensions are fully sorted. (The "II" variant, where only rows and columns are individually sorted, needs a staircase two-pointer instead.)

---

**Problem 76: Find First and Last Position of Element in Sorted Array**
```python
def search_range(nums, target):
    def find_left():
        lo, hi = 0, len(nums) - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] >= target:
                if nums[mid] == target: ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans

    def find_right():
        lo, hi = 0, len(nums) - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] <= target:
                if nums[mid] == target: ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    return [find_left(), find_right()]
```
Time O(log n), Space O(1). **Pattern:** two separate binary searches for the lower and upper bound, each a slight tweak of the classic template. This is the cleanest demonstration of Templates 2 and 3 in practice — equivalently reusable via `bisect_left`/`bisect_right`.

---

**Problem 77: Find Peak Element**
```python
def find_peak_element(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1   # uphill to the right, peak is right of mid
        else:
            hi = mid       # downhill or plateau, peak is at/left of mid
    return lo
```
Time O(log n), Space O(1). **Pattern:** follow the "uphill" direction — if `nums[mid] < nums[mid+1]`, a peak must exist in the right half; else a peak is at or left of mid. Any array is guaranteed to have at least one local max, so this always terminates correctly.

---

**Problem 78: Kth Smallest Element in a Sorted Matrix**
```python
def kth_smallest(matrix, k):
    n = len(matrix)
    lo, hi = matrix[0][0], matrix[-1][-1]
    while lo < hi:
        mid = (lo + hi) // 2
        count, j = 0, n - 1
        for i in range(n):
            while j >= 0 and matrix[i][j] > mid:
                j -= 1
            count += j + 1
        if count < k:
            lo = mid + 1
        else:
            hi = mid
    return lo
```
Time O(n log(max-min)), Space O(1). **Pattern:** binary search on VALUE (not index) — count how many elements are ≤ mid by walking each row with a two-pointer from the top-right corner; the answer is the smallest value with at least k elements ≤ it. (A min-heap version with O(k log n) is the alternative — see Chapter 7.)

---

**Problem 79: Classic Binary Search (sorted array)**
```python
def classical_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
Time O(log n), Space O(1). **Pattern:** the canonical exact-match search (Template 1). Master the three templates; this is the simplest one to verify correctness on "one element," "empty," and "not found" cases.

---

**Problem 80: Sqrt(x) (integer square root)**
```python
def my_sqrt(x):
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2   # round up for lo = mid pattern
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo
```
Time O(log x), Space O(1). **Pattern:** search-on-answer where the predicate "mid²  <= x" is monotonic; we want the largest feasible mid → upper-bound template with round-up `mid = (lo+hi+1)//2`. This is the crucial "lo = mid needs round up" example that prevents infinite loops.

---

### 5.4 Edge Cases & Pitfalls

**Edge cases to always check:**
- **Empty array** — classic search must return -1 without indexing.
- **Single element** — matches the target or not; `while lo <= hi` handles it.
- **Target smaller than all / larger than all** — lo/hi converge and return -1 (or boundary index).
- **Duplicates in rotated array** — `nums[lo] == nums[mid] == nums[hi]` breaks the branch selection; handle by advancing lo/hi (O(n) worst case) — a known gotcha.
- **x = 0, x = 1 for Sqrt** — return 0 and 1 respectively; the upper-bound loop handles them, just verify manually.
- **k = n*n in Kth Smallest** — answer is the largest element (hi).
- **TimeMap with no prior value** — return `''` (none); see quick-fire.

**Common pitfalls:**
- **Picking the wrong template** — using exact-match (`lo <= hi`) for boundary searches causes infinite loops; using boundary (`lo < hi`) for exact match returns off-by-one. Decide FIRST, then code.
- **Not rounding up `mid` when you set `lo = mid`** — the classic `(lo+hi+1)//2` bug; with `(lo+hi)//2` and `lo = mid`, lo never advances near the end → infinite loop.
- **Comparing against the wrong endpoint in rotated arrays** — for find-min, compare `nums[mid]` to `nums[hi]`, not `nums[lo]`.
- **Forgetting to reseed hi to the value range in search-on-answer** — Koko's hi must be `max(piles)`, not `len(piles)`.
- **Search 2D Matrix index conversion** — `row = mid // n`, `col = mid % n` where n = COLUMNS. Swapping these is a silent bug.

### 5.5 Mock Drill

**Mock interview sequence (aim 8-12 min each):**
1. Classic search → find first/last position (the boundary extension)
2. Sqrt(x) — justify the round-up choice out loud
3. Search rotated array → find minimum rotated (same rotated logic)
4. Koko eating bananas → capacity to ship (the search-on-answer family)

**Mock interview questions to answer out loud:**
- "When do I use `while lo <= hi` vs `while lo < hi`?" — `<=` for exact match with `lo=mid+1`/`hi=mid-1`; `<` for boundary with one branch being `lo=mid+1` or `hi=mid`.
- "When do I round mid up?" — whenever the "keep mid" branch sets `lo = mid` (upper bound). Use `(lo+hi+1)//2`.
- "Why is binary search O(log n)?" — each step halves the search space.
- "What's 'binary search on the answer'?" — when the predicate over a value range is monotonic, binary search that range rather than the array itself.

**Self-test tip:** after writing any binary search, run it on the smallest possible range (length 2 and length 3) and confirm there is no infinite loop and the boundary is correct.

### 5.6 Chapter Quiz

**1. Which loop condition is correct for exact-match binary search?**
(a) while lo < hi
(b) while lo <= hi
(c) while lo != hi
(d) while True

**Answer: b**

**2. When you set `lo = mid` in the "keep mid" branch, what must mid be?**
(a) The floor `(lo+hi)//2`
(b) The ceiling `(lo+hi+1)//2`
(c) Either — it doesn't matter
(d) lo

**Answer: b**

**3. In Search in Rotated Sorted Array, what tells you the left half is sorted?**
(a) nums[lo] <= nums[mid]
(b) nums[mid] <= nums[hi]
(c) nums[lo] <= nums[hi]
(d) mid % 2 == 0

**Answer: a**

**4. Koko Eating Bananas is an example of:**
(a) Exact-match search
(b) Search on the answer space with a monotonic feasibility predicate
(c) Greedy
(d) Sorting

**Answer: b**

**5. In Search a 2D Matrix, to convert a flat index mid to 2D you use (n = number of columns):**
(a) row = mid // m, col = mid % m
(b) row = mid // n, col = mid % n
(c) row = mid % n, col = mid // n
(d) row = mid // m, col = mid % n

**Answer: b**

### 5.7 Quick-Fire / Pattern-Hint List

These extend the binary-search patterns above — state the approach without re-deriving:

- **Capacity to Ship Packages Within D Days** — search on answer, same shape as Koko (Problem 73): feasibility of "can ship within D days" is monotonic in capacity.
- **Split Array Largest Sum** — search on answer over the max-subarray-sum, lower-bound template.
- **Time-Based Key-Value Store** — dict of key → timeline list + binary search for the largest timestamp ≤ query (Template 1 with "last valid" tracking).
- **Find the Smallest Letter Greater Than Target** — lower bound over the char array.
- **Search Insert Position** — lower bound (first index where arr[i] >= target).
- **Arranging Coins** — search on answer for max k with k·(k+1)//2 <= n.
- **Valid Perfect Square** — upper-bound sqrt check with `mid*mid == x`.

### 5.8 Summary

- Binary search = a monotonic predicate over a well-defined range; the "sorted array" case is just the most obvious instance.
- Three templates: **exact-match** (`lo <= hi`), **lower bound** (`lo < hi`, round down, keep `hi=mid`), **upper bound** (`lo < hi`, round up, keep `lo=mid`).
- Off-by-one errors come from mixing templates or not rounding mid up when you keep `lo = mid`.
- When the predicate is a monotonic "can I do it with X?" over a range, search-on-answer turns a simulation-heavy problem into O(log range · cost(feasibility)).

**Practical Takeaways:**
1. State the predicate OUT LOUD before coding — "is it feasible at this speed?" — and confirm it's monotonic.
2. Decide `lo <= hi` vs `lo < hi` and which branch keeps the mid, THEN round mid accordingly.
3. For rotated arrays, compare against `nums[hi]` for find-min and use the sorted-half test for search.
4. If a problem says "maximize X such that condition" or "minimize X such that condition," think search-on-answer immediately.

### 5.9 Exercises

1. Implement `my_sqrt` with BOTH `(lo+hi)//2` and `(lo+hi+1)//2` and observe which infinite-loops. Explain why.

2. Solve "Capacity to Ship Packages Within D Days" by adapting Koko's template.

3. Solve "Split Array Largest Sum" using binary search on the max-subarray-sum — another search-on-answer.

4. Implement find_first/last using the `bisect` module (`bisect_left`/`bisect_right`) and compare with your hand-rolled versions.

5. Write a rotated-array search that handles duplicates (advance lo/hi when all three endpoints are equal).

6. Solve "Search a 2D Matrix II" (rows and columns individually sorted) using the staircase two-pointer, and explain why flat binary search fails there.

---

### 5.10 Mock Drill

**Timed sequence (aim 10-12 min per problem, read the predicate aloud first):**
1. Classic Binary Search (Problem 79) — nail `lo <= hi` exact-match cold.
2. Find Min in Rotated Sorted Array (Problem 72) — practice comparing `mid` against `nums[hi]`.
3. Search in Rotated Sorted Array (Problem 71) — solve using the sorted-half test.
4. Koko Eating Bananas (Problem 73) — search-on-answer; state "is it feasible at speed k?" and check monotonicity.
5. Find Peak Element (Problem 77) — reason about why the upslope guarantees a peak.

**Mock interview questions to answer out loud:**
- "Which template, and why?" — exact-match returns a value; lower/upper bound returns an insertion position or a minimal-feasible answer.
- "What happens when `lo` stays `mid`?" — you must round `mid` UP (`(lo+hi+1)//2`) or the search can infinite-loop when `hi - lo == 1`.
- "How do you find the boundary between the two sorted halves of a rotated array?" — binary search the minimum: while `nums[mid] > nums[hi]`, the min is in the right half; otherwise it's at or left of `mid`.
- "When is binary search O(log n) over a NON-array answer space?" — whenever feasibility is monotonic, e.g. speed in Koko, capacity in Ship Packages, time in Time-Based KV.

**Verification ritual:** before submitting, run the search on an array of length 1, then length 2, then a "target not present" case. These three catch the majority of off-by-one and template-mixing bugs.
