## Chapter 5: Binary Search

### 5.1 Theory
Binary search isn't just "search a sorted array" — its real power is the **"search on the answer"** pattern: whenever a problem has a monotonic yes/no condition over a range of possible answers (even if nothing is literally "sorted"), binary search the answer space itself.

**Company signal:** "Search on answer" problems (Koko Eating Bananas, Capacity to Ship Packages) are a favorite Medium-tier question at Google and Amazon — a strong signal of maturity when a candidate recognizes this pattern unprompted.

### 5.2 Templates
```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1

def search_on_answer_template(lo, hi, is_feasible):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_feasible(mid):
            hi = mid
        else:
            lo = mid + 1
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
Time O(log n), Space O(1). **Pattern:** one half is always sorted — determine which, then check if target lies within it.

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
Time O(log n), Space O(1).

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
Time O(n log(max(piles))), Space O(1). **Pattern:** search on answer — feasibility is monotonic in speed.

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

### 5.4 Quick-Fire List
75. Search a 2D Matrix — treat as flattened 1D sorted array via index math
76. Find First and Last Position of Element — two binary searches (leftmost/rightmost bound)
77. Capacity to Ship Packages Within D Days — search on answer, same shape as Koko
78. Split Array Largest Sum — search on answer over max-subarray-sum
79. Find Peak Element — binary search using slope direction
80. Kth Smallest Element in a Sorted Matrix — binary search on value range + count-how-many-≤-mid

---
