## Chapter 11: Greedy Algorithms

### 11.1 Theory
Greedy works when the locally optimal choice at each step provably leads to a globally optimal solution — this usually requires sorting first and often needs an "exchange argument" to justify (if you can show swapping any two adjacent choices never improves the result, greedy is safe). When in doubt about whether greedy actually works for a problem, DP is the safer fallback — but greedy solutions are dramatically simpler and faster when they do apply, so always check first.

**Company signal:** Interval scheduling (Meeting Rooms, Non-overlapping Intervals) is a very common Medium-tier greedy question across all companies — recognizable instantly by "intervals" + "maximum/minimum count" phrasing.

### 11.2 Full Solutions

**Problem 176: Jump Game**
```python
def can_jump(nums):
    max_reach = 0
    for i, n in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + n)
    return True
```
Time O(n), Space O(1). **Greedy insight:** track the furthest index reachable so far; if we ever reach an index beyond that, we're stuck.

---

**Problem 177: Gas Station**
```python
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    total = start = 0
    for i in range(len(gas)):
        total += gas[i] - cost[i]
        if total < 0:
            start = i + 1
            total = 0
    return start
```
Time O(n), Space O(1). **Greedy insight:** if the tank goes negative starting from `start`, no station between `start` and the failure point could be a valid start either — safe to jump past all of them.

---

**Problem 178: Non-overlapping Intervals (minimum removals)**
```python
def erase_overlap_intervals(intervals):
    if not intervals: return 0
    intervals.sort(key=lambda x: x[1])
    count = 0
    prev_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < prev_end:
            count += 1
        else:
            prev_end = end
    return count
```
Time O(n log n), Space O(1). **Greedy insight:** sort by END time — always keep the interval that ends earliest, since it leaves the most room for future intervals.

---

**Problem 179: Candy**
```python
def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
    return sum(candies)
```
Time O(n), Space O(n). **Pattern:** two greedy passes — left-to-right handles "increasing" neighbors, right-to-left handles "decreasing" neighbors, take the max of both constraints per index.

### 11.3 Quick-Fire List
180. Minimum Number of Arrows to Burst Balloons — sort by end, count non-overlapping groups
181. Partition Labels — track last occurrence index of each char, greedily extend partition
182. Queue Reconstruction by Height — sort by height desc then insert at k-index
183. Two City Scheduling — sort by cost difference, assign greedily
184. Minimum Platforms (train scheduling) — sort arrivals/departures separately, two-pointer sweep

---
