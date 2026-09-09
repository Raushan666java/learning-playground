## Chapter 11: Greedy Algorithms

### 11.1 Theory

Greedy works when the locally optimal choice at each step provably leads to a globally optimal solution. The core idea: at every decision point, pick the best option right now without reconsidering. This is only correct when the problem has the right structure — and proving that structure is where the "exchange argument" comes in.

**When greedy works:**
- The problem has **greedy-choice property**: an optimal solution includes the locally optimal choice.
- The problem has **optimal substructure**: after making the greedy choice, the remaining subproblem also has an optimal solution reachable by greedy.

**The exchange argument (proving greedy is correct):**
1. Assume an optimal solution O that does NOT make the greedy choice.
2. Show that you can "exchange" one choice in O for the greedy choice without making the solution worse.
3. By repeating this exchange, transform O into the greedy solution — proving greedy is optimal.

**When greedy fails — fallback to DP:**
- If the problem asks for "maximum/minimum count" with constraints that depend on future choices, greedy may fail. Example: Coin Change (greedy fails for coins [1,3,4] target=6 — greedy gives 4+1+1=3 coins, optimal is 3+3=2 coins).
- If you cannot construct the exchange argument, use DP instead. DP explores all possibilities; greedy commits to one.

**Greedy vs DP decision tree:**
- Greedy = make one choice at each node, prune all other branches. O(n log n) typically.
- DP = explore all choices at each node, memoize results. O(n^2) or O(n*capacity) typically.
- Always try greedy first. If you suspect it fails, verify with a counterexample, then switch to DP.

**Common greedy patterns:**
1. **Sort by some criterion, then iterate.** (Intervals by end time, tasks by deadline, activities by finish time.)
2. **Track a running extremum.** (Max reach in Jump Game, running balance in Gas Station.)
3. **Two-pass processing.** (Candy: left-to-right then right-to-left.)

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
Time O(n), Space O(1). **Greedy insight:** track the furthest index reachable so far; if we ever reach an index beyond that, we're stuck. This is O(n) vs the O(n^2) DP approach — greedy is dramatically simpler when it works.

---

**Problem 177: Jump Game II (minimum jumps)**
```python
def jump(nums):
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                break
    return jumps
```
Time O(n), Space O(1). **Pattern:** BFS-like level processing — `current_end` marks the boundary of the current "jump level." When we reach that boundary, we must jump, and `farthest` tells us how far the next jump reaches.

---

**Problem 178: Gas Station**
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
Time O(n), Space O(1). **Greedy insight:** if the tank goes negative starting from `start`, no station between `start` and the failure point could be a valid start either — safe to jump past all of them. The global check (`sum(gas) < sum(cost)`) ensures a solution exists.

---

**Problem 179: Non-overlapping Intervals (minimum removals)**
```python
def erase_overlap_intervals(intervals):
    if not intervals:
        return 0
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
Time O(n log n), Space O(1). **Greedy insight:** sort by END time — always keep the interval that ends earliest, since it leaves the most room for future intervals. Each time the current interval overlaps with the previous, we must remove one; removing the one that ends later is always at least as good.

---

**Problem 180: Minimum Number of Arrows to Burst Balloons**
```python
def find_min_arrows(points):
    if not points:
        return 0
    points.sort(key=lambda x: x[1])
    arrows = 1
    prev_end = points[0][1]
    for start, end in points[1:]:
        if start > prev_end:
            arrows += 1
            prev_end = end
    return arrows
```
Time O(n log n), Space O(1). **Pattern:** same as Non-overlapping Intervals — sort by end, count how many non-overlapping groups exist. Each group can be burst by one arrow at the group's rightmost endpoint.

---

**Problem 181: Candy**
```python
def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)
```
Time O(n), Space O(n). **Pattern:** two greedy passes — left-to-right handles "increasing" neighbors, right-to-left handles "decreasing" neighbors, take the max of both constraints per index. Each pass alone satisfies one direction; together they satisfy both.

---

**Problem 182: Task Scheduler**
```python
from collections import Counter

def least_interval(tasks, n):
    counts = Counter(tasks)
    max_freq = max(counts.values())
    max_count = sum(1 for v in counts.values() if v == max_freq)
    min_length = (max_freq - 1) * (n + 1) + max_count
    return max(min_length, len(tasks))
```
Time O(tasks), Space O(1) (at most 26 letters). **Pattern:** the bottleneck is the most frequent task. Between its occurrences, you need at least n idle slots (or other tasks). If there are ties for max frequency, add them to the last "frame." The result is at least the total number of tasks.

---

**Problem 183: Partition Labels**
```python
def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            result.append(end - start + 1)
            start = end + 1
    return result
```
Time O(n), Space O(1) (at most 26 letters). **Pattern:** compute the last occurrence of each character. Extend the current partition's end to the max last-seen index of all characters encountered. When `i == end`, the partition is complete.

---

**Problem 184: Queue Reconstruction by Height**
```python
def reconstruct_queue(people):
    people.sort(key=lambda x: (-x[0], x[1]))
    result = []
    for h, k in people:
        result.insert(k, [h, k])
    return result
```
Time O(n^2), Space O(n). **Pattern:** sort by height descending (taller first), then by k ascending. Insert each person at index k — because all taller people are already placed, index k gives the correct number of people in front who are taller.

---

**Problem 185: Two City Scheduling**
```python
def two_city_sched_cost(costs):
    costs.sort(key=lambda x: x[0] - x[1])
    n = len(costs) // 2
    total = 0
    for i in range(n):
        total += costs[i][0]
    for i in range(n, 2 * n):
        total += costs[i][1]
    return total
```
Time O(n log n), Space O(1). **Pattern:** sort by cost difference (city A cost - city B cost). The first n people go to city A (cheapest for A relative to B), the rest go to city B.

### 11.3 Quick-Fire List
186. Minimum Platforms (train scheduling) — sort arrivals/departures separately, two-pointer sweep
187. Job Sequencing Problem — sort by deadline descending, use Union-Find or greedy slot assignment
188. Fractional Knapsack — sort by value/weight ratio descending, take as much as possible of each
189. Lemonade Change — track bills in hand, give change greedily (largest first)
190. Minimum Cost to Hire K Workers — sort by ratio wage/quality, use max-heap for k workers
191. IPO (at most k projects) — max-heap of affordable projects by profit, pick top k
192. Hand of Straights — greedy group formation with a min-heap or sorted approach
193. Check if a string can be a palindrome after at most one swap — count odd-frequency chars
194. Planting Flowers (no adjacent) — greedy slot filling with boundary checks

---

**Problem 186: Minimum Platforms (Train Scheduling)**
```python
def minimum_platforms(arrivals, departures):
    arrivals.sort()
    departures.sort()
    platforms = 0
    max_platforms = 0
    i = j = 0
    while i < len(arrivals):
        if arrivals[i] <= departures[j]:
            platforms += 1
            max_platforms = max(max_platforms, platforms)
            i += 1
        else:
            platforms -= 1
            j += 1
    return max_platforms
```
Time O(n log n), Space O(1). **Pattern:** two-pointer sweep — increment count when a train arrives, decrement when one departs. The maximum count during the sweep is the answer. Sort arrivals and departures independently.

---

**Problem 187: Lemonade Change**
```python
def lemonade_change(bills):
    five = ten = 0
    for bill in bills:
        if bill == 5:
            five += 1
        elif bill == 10:
            if five == 0:
                return False
            five -= 1
            ten += 1
        else:
            if ten > 0 and five > 0:
                ten -= 1
                five -= 1
            elif five >= 3:
                five -= 3
            else:
                return False
    return True
```
Time O(n), Space O(1). **Pattern:** greedy change-making — always prefer giving a $10 bill as change for $20 (since $10 can only be used as change, while $5 can be used for both $10 and $20). Track counts of $5 and $10 bills.

---

**Problem 188: Task Scheduler (variant — optimal schedule)**
```python
from collections import Counter
import heapq

def least_interval_optimized(tasks, n):
    counts = Counter(tasks)
    max_heap = [-c for c in counts.values()]
    heapq.heapify(max_heap)
    time = 0
    while max_heap:
        temp = []
        for _ in range(n + 1):
            if max_heap:
                count = -heapq.heappop(max_heap) - 1
                if count > 0:
                    temp.append(-count)
        for t in temp:
            heapq.heappush(max_heap, t)
        if max_heap:
            time += n + 1
        else:
            time += len(temp)
    return time
```
Time O(n log k) where k = unique tasks, Space O(k). **Pattern:** simulate the scheduling process — at each "round," pick the most frequent remaining task, schedule it with n idle slots between occurrences. The heap ensures we always pick the most urgent task.

---

**Problem 189: IPO (at most k projects)**
```python
import heapq

def find_maximized_capital(k, w, profits, capital):
    n = len(profits)
    projects = sorted(zip(capital, profits))
    max_heap = []
    idx = 0
    for _ in range(k):
        while idx < n and projects[idx][0] <= w:
            heapq.heappush(max_heap, -projects[idx][1])
            idx += 1
        if not max_heap:
            break
        w -= heapq.heappop(max_heap)
    return w
```
Time O(n log n + k log n), Space O(n). **Pattern:** greedy — always pick the most profitable project you can afford. Use a min-heap sorted by capital to find affordable projects, and a max-heap of profits to pick the best one.

---

### 11.4 Edge Cases

- **Empty input:** `erase_overlap_intervals([])` should return 0. Always check `if not intervals` before sorting.
- **Single interval:** zero removals needed. Return 0 immediately.
- **All intervals overlap:** must remove all but one. Result = n - 1.
- **No intervals overlap:** no removals needed. Result = 0.
- **Single task in Task Scheduler:** even with n > 0, result is 1 (you can't have idle time with only one task).
- **All tasks are the same:** must have idle periods between them. Result = (count - 1) * (n + 1) + 1.
- **Gas Station with equal total gas and cost:** any station can be the start — the algorithm will find the correct one.
- **All ratings equal in Candy:** everyone gets 1 candy. Two passes don't change anything.
- **Jump Game with single element:** always True (already at the last index).

### 11.5 Common Mistakes

1. **Sorting by wrong criterion.** In Non-overlapping Intervals, sort by END time, not start time. Sorting by start time fails because a late-starting but long interval can block many short ones.
2. **Forgetting the global feasibility check.** In Gas Station, check `sum(gas) < sum(cost)` first. Without this, the algorithm may return a wrong index when no solution exists.
3. **Using greedy when it doesn't work.** Coin Change with arbitrary denominations is NOT a greedy problem. If you cannot prove the exchange argument, use DP.
4. **Off-by-one in interval comparison.** Non-overlapping Intervals: `start < prev_end` counts overlapping intervals (strict <). If the problem says "touching is ok" (start <= prev_end), adjust accordingly.
5. **Not sorting before greedy.** Most greedy algorithms require sorted input. Skipping the sort step is the most common structural error.
6. **Two-pass Candy: wrong direction.** Left-to-right handles ratings[i] > ratings[i-1]. Right-to-left handles ratings[i] > ratings[i+1]. Swapping the directions or using the wrong comparison breaks the invariant.
7. **Task Scheduler: forgetting to handle ties.** When multiple tasks share the max frequency, they go in the last "frame" and increase the minimum intervals. The formula is `(max_freq - 1) * (n + 1) + count_of_max_freq`.
8. **Greedy on unsorted input for scheduling.** Train scheduling requires sorting arrivals and departures independently, then using a two-pointer sweep — not processing events in raw order.

### 11.6 Mock Interview Tips

- **State the greedy choice explicitly.** "I'll always pick the interval that ends earliest because it leaves the most room for future intervals." This shows you understand WHY greedy works here.
- **Try to prove it with the exchange argument.** "If the optimal solution skips this interval, we can swap it in and the solution doesn't get worse." This is the strongest signal of algorithmic maturity.
- **Give a counterexample when greedy fails.** "Greedy doesn't work for Coin Change because [1,3,4] target=6: greedy gives 4+1+1=3 coins, but optimal is 3+3=2." This shows you know the boundary.
- **Mention time complexity.** "After sorting, this is O(n log n) for the sort and O(n) for the sweep, so O(n log n) total." This shows you think about efficiency.
- **Draw the sorted order.** For interval problems, draw the intervals on a number line after sorting. This helps both you and the interviewer verify the approach.
- **For follow-ups:** "What if we need the maximum number of non-overlapping intervals?" is the complement — same algorithm, different count (count kept instead of count removed).

### 11.7 Greedy vs DP Decision Framework

The hardest part of greedy problems is proving that greedy works. Use this framework:

**Step 1: Try greedy.** Sort by the most natural criterion and iterate. If it works, you're done in O(n log n).

**Step 2: Check with a counterexample.** Construct a small input where greedy fails. If you find one, switch to DP.

**Step 3: Prove with exchange argument (if greedy works).**
- Let OPT be the optimal solution.
- Let GREEDY be your greedy solution.
- Show that you can transform OPT into GREEDY by swapping choices one at a time.
- At each swap, the solution doesn't get worse.
- Therefore, GREEDY is at least as good as OPT.

**Common patterns where greedy works:**
- Interval scheduling (sort by end time)
- Activity selection
- Huffman coding (merge smallest frequencies first)
- Fractional knapsack (sort by value/weight ratio)

**Common patterns where greedy FAILS:**
- 0/1 Knapsack (greedy by value/weight ratio fails)
- Coin Change with arbitrary denominations
- Longest increasing subsequence (greedy by picking smallest fails)
- Matrix chain multiplication

### 11.8 Advanced Greedy Techniques

**Sorting as preprocessing:**
Most greedy problems start with sorting. The key insight is choosing WHAT to sort by:
- Sort by end time: interval scheduling, non-overlapping intervals
- Sort by start time: merge intervals, meeting rooms
- Sort by value/weight ratio: fractional knapsack
- Sort by deadline: job sequencing
- Sort by height descending: queue reconstruction

**Two-pointer after sorting:**
Some greedy problems benefit from sorting + two pointers:
- Two Sum (sorted input): O(n) with two pointers from both ends
- 3Sum: sort + fix one element + two pointers on the rest
- Container With Most Water: two pointers from both ends, move the shorter one

**Priority queue (heap) for online greedy:**
When you can't sort everything upfront (streaming data), use a heap:
- Task Scheduler: max-heap of task frequencies
- IPO: max-heap of affordable project profits
- Reorganize String: max-heap of character frequencies

**Sweep line (event-based greedy):**
Process events in order, maintaining a running state:
- Minimum Platforms: sort arrivals/departures, sweep with counter
- Meeting Rooms II: heap-based sweep for overlapping intervals
- Employee Free Time: sweep line over all schedules

### 11.9 Interview Checklist for Greedy Problems

Before committing to a greedy solution, verify:

1. **Can you state the greedy choice explicitly?** "Always pick the interval that ends earliest." If you can't state it in one sentence, you don't understand the problem.
2. **Can you justify it?** Either with the exchange argument or a clear intuition. "Picking the earliest-ending interval leaves the most room for others."
3. **Can you construct a counterexample?** If you can't find any counterexample, greedy is probably correct. If you find one quickly, greedy is wrong — switch to DP.
4. **What's the sorting criterion?** Every greedy algorithm needs a well-defined ordering. State it: "sort by end time ascending."
5. **What are the edge cases?** Empty input, single element, all-equal elements, ties in the sort key.

**The 60-second greedy test:**
- If the problem is "maximum/minimum count with intervals" -> sort by end, greedy sweep.
- If the problem is "can we reach / does it connect" -> track running max/balance.
- If the problem involves "choose the cheapest/largest" -> sort by that criterion.
- If the problem has "future dependencies" -> probably DP, not greedy.
- If the problem "must use each element once" and order matters -> often backtracking or DP.
