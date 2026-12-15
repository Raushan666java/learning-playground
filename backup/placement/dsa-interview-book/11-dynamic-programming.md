## Chapter 10: Dynamic Programming

### 10.1 Theory — The Actual Skill Being Tested

DP is not "know 50 DP problems." It's: **identify overlapping subproblems + optimal substructure, write the recursive brute force first, then add memoization, then (optionally) convert to bottom-up.** The single biggest interview mistake is jumping straight to a DP table without first stating the recursive relation out loud. Always narrate: "Let dp(i) represent ___. The recurrence is dp(i) = ___ because ___."

**Two conditions for DP:**
1. **Overlapping subproblems:** the same subproblem is solved multiple times (e.g., fib(5) calls fib(4) and fib(3), but fib(4) also calls fib(3) — fib(3) is solved twice). Without memoization, the recursion tree has exponential redundant work.
2. **Optimal substructure:** the optimal solution to the whole problem can be built from optimal solutions to its subproblems. If this holds, you can express the problem as a recurrence relation.

**Memoization (top-down) vs Tabulation (bottom-up):**
- **Top-down with memoization:** write the natural recursive solution, add `@lru_cache` or a memo dict. Pros: only computes subproblems that are actually needed, easier to think about. Cons: recursion overhead, potential stack overflow for deep recursion.
- **Bottom-up tabulation:** fill a table iteratively from base cases upward. Pros: no recursion overhead, predictable memory access. Cons: may compute unnecessary subproblems, harder to derive the order of computation.
- **When to use which:** in interviews, top-down is almost always faster to write correctly. Convert to bottom-up only if asked or if recursion depth is a concern.

**The DP interview workflow:**
1. Define what dp(i) or dp(i, j) represents (state definition).
2. Write the recurrence relation (how does the current state depend on previous states?).
3. Identify base cases (what are the smallest subproblems?).
4. Determine computation order (what must be computed before what?).
5. Add memoization or build the table.
6. Return the answer from the full problem state.

**Company signal:** DP is the most feared and most senior-signaling chapter — Google, Amazon, and Meta lean on it heavily for Medium-Hard rounds. Getting the recursive relation right, out loud, before coding, is what actually separates strong candidates here — not typing speed.

### 10.2 Templates

```python
from functools import lru_cache

# ============ Top-down memoization ============
def top_down_template(n):
    @lru_cache(maxsize=None)
    def dp(i):
        if i <= base_case:
            return base_value
        return combine(dp(i - 1), dp(i - 2))  # define per problem
    return dp(n)

# ============ Bottom-up tabulation — 1D ============
def bottom_up_1d(n):
    dp = [0] * (n + 1)
    dp[0] = base_value
    for i in range(1, n + 1):
        dp[i] = combine(dp[i - 1], ...)
    return dp[n]

# ============ Bottom-up tabulation — 2D (strings/grids) ============
def bottom_up_2d(m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = combine(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]

# ============ Space-optimized 1D (only need previous 1-2 values) ============
def space_optimized_1d(n):
    prev2, prev1 = base_val2, base_val1
    for i in range(start, n + 1):
        curr = combine(prev1, prev2)
        prev2, prev1 = prev1, curr
    return prev1
```

**Choosing the right template:**
- If the state depends on i-1 and i-2 only: space-optimize to O(1).
- If the state depends on the full array up to i: use 1D array of size n+1.
- If the state involves two sequences or a grid: use 2D array.
- If the state involves three or more dimensions: consider whether a different approach (greedy, binary search) might be simpler.

### 10.3 Full Solutions

**Problem 149: Climbing Stairs**
```python
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b
```
Time O(n), Space O(1). **Recurrence:** dp(n) = dp(n-1) + dp(n-2) — Fibonacci in disguise. At each step, you can take 1 or 2 steps, so the number of ways to reach step n is the sum of ways to reach steps n-1 and n-2.

---

**Problem 150: House Robber**
```python
def rob(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr
```
Time O(n), Space O(1). **Recurrence:** dp(i) = max(dp(i-1), dp(i-2) + nums[i]) — either skip this house (take dp(i-1)) or rob it (take dp(i-2) + current value, since adjacent houses can't both be robbed).

---

**Problem 151: House Robber II (circular houses)**
```python
def rob(nums):
    if len(nums) == 1:
        return nums[0]

    def rob_linear(houses):
        prev, curr = 0, 0
        for h in houses:
            prev, curr = curr, max(curr, prev + h)
        return curr

    # Either skip the first house or skip the last house
    return max(rob_linear(nums[1:]), rob_linear(nums[:-1]))
```
Time O(n), Space O(1). **Pattern:** in a circle, houses 0 and n-1 are adjacent and can't both be robbed. Solve two linear subproblems (exclude first, exclude last) and take the max. Reduces directly to House Robber I.

---

**Problem 152: Coin Change (minimum coins)**
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```
Time O(amount * coins), Space O(amount). **Recurrence:** dp(a) = 1 + min over all coins c of dp(a-c). If no combination of coins makes the amount, return -1.

---

**Problem 153: Longest Increasing Subsequence**
```python
import bisect

def length_of_lis(nums):
    tails = []
    for n in nums:
        pos = bisect.bisect_left(tails, n)
        if pos == len(tails):
            tails.append(n)
        else:
            tails[pos] = n
    return len(tails)
```
Time O(n log n), Space O(n). **Pattern:** `tails[i]` = smallest tail value achievable for an increasing subsequence of length i+1 — binary search gives O(n log n) over the O(n^2) DP version (know both; mention the O(n^2) DP relation first, then optimize).

**The O(n^2) DP version (know this first for the interview):**
```python
def length_of_lis_dp(nums):
    n = len(nums)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
```

---

**Problem 154: Longest Common Subsequence**
```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]
```
Time O(m * n), Space O(m * n). **Recurrence:** if chars match, extend diagonal (dp[i-1][j-1] + 1); else take the best of dropping one character from either string (max(dp[i-1][j], dp[i][j-1])).

---

**Problem 155: Edit Distance**
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]
```
Time O(m * n), Space O(m * n). **Recurrence:** if chars match, no cost (dp[i-1][j-1]); else 1 + min(delete from word1, insert into word1, replace in word1).

---

**Problem 156: 0/1 Knapsack**
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][capacity]
```
Time O(n * capacity), Space O(n * capacity). **The foundational knapsack pattern — Partition Equal Subset Sum, Target Sum, and Ones and Zeroes are all direct variations of this exact recurrence.** For each item, either skip it (take previous value) or include it (add its value + best value for remaining capacity).

---

**Problem 157: Word Break**
```python
def word_break(s, word_dict):
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[-1]
```
Time O(n^2), Space O(n). **Recurrence:** dp(i) = True if any split point j exists where dp(j) is True and s[j:i] is a valid word. dp[0] = True (empty string is trivially breakable).

---

**Problem 158: Partition Equal Subset Sum**
```python
def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    return dp[target]
```
Time O(n * target), Space O(target). **Pattern:** knapsack variant — can we select a subset that sums to total/2? Process items right-to-left in the inner loop to avoid using the same item twice (0/1 knapsack in 1D).

---

**Problem 159: Longest Palindromic Substring**
```python
def longest_palindrome(s):
    n = len(s)
    start, max_len = 0, 1

    def expand(l, r):
        while l >= 0 and r < n and s[l] == s[r]:
            if r - l + 1 > max_len:
                start, max_len = l, r - l + 1
            l -= 1
            r += 1

    for i in range(n):
        expand(i, i)      # odd-length palindrome
        expand(i, i + 1)  # even-length palindrome

    return s[start:start + max_len]
```
Time O(n^2), Space O(1). **Pattern:** expand around every possible center (each character for odd-length, each gap between characters for even-length). This is simpler and more practical than the O(n) Manacher's algorithm for interviews.

### 10.4 Quick-Fire List
160. Maximum Subarray (Kadane's) — see Ch.1 #11, also classifiable as 1D DP
161. Maximum Product Subarray — track running max AND min (handles sign flips)
162. Decode Ways — dp(i) = dp(i-1) [if valid single digit] + dp(i-2) [if valid two digit]
163. Perfect Squares — dp(n) = 1 + min over perfect squares <= n of dp(n - square)
164. Unique Paths — dp(i,j) = dp(i-1,j) + dp(i,j-1), grid DP
165. Minimum Path Sum — same grid shape, take min instead of sum
166. Triangle (min path sum) — bottom-up, dp(i,j) = min(dp(i+1,j), dp(i+1,j+1)) + triangle[i][j]
167. Target Sum — knapsack variant, convert +/- assignment into a subset-sum problem
168. Best Time to Buy/Sell Stock with Cooldown — state machine DP (holding/not-holding/cooldown)
169. Best Time to Buy/Sell Stock with Transaction Fee — state machine DP, subtract fee on sell
170. House Robber III (tree DP) — DFS returning (rob_this_node, skip_this_node) tuple
171. Distinct Subsequences — 2D DP counting ways, similar shape to LCS but counting not matching
172. Interleaving String — 2D DP, dp(i,j) = can s1[:i]+s2[:j] interleave to form s3[:i+j]
173. Regular Expression Matching — 2D DP handling '.' and '*' wildcard cases
174. Maximum Profit in Job Scheduling — DP + binary search on sorted end times
175. Russian Doll Envelopes — sort + LIS pattern (reduces to Problem 153)

---

**Problem 160: Best Time to Buy and Sell Stock (one transaction)**
```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    for p in prices:
        min_price = min(min_price, p)
        max_profit = max(max_profit, p - min_price)
    return max_profit
```
Time O(n), Space O(1). **Pattern:** track the minimum price seen so far, and at each step compute the profit if we sold today. This is greedy-like but the recurrence dp[i] = max(dp[i-1], prices[i] - min(prices[0:i])) is DP in disguise.

---

**Problem 161: Maximum Product Subarray**
```python
def max_product(nums):
    result = max(nums)
    cur_max = cur_min = 1
    for n in nums:
        vals = (n, n * cur_max, n * cur_min)
        cur_max, cur_min = max(vals), min(vals)
        result = max(result, cur_max)
    return result
```
Time O(n), Space O(1). **Pattern:** track both running max AND running min because a negative number flips signs — the current minimum (large negative) times a negative number becomes a large positive. At each step, the new max/min comes from {n, n*cur_max, n*cur_min}.

---

**Problem 162: Decode Ways**
```python
def num_decodings(s):
    if not s or s[0] == '0':
        return 0
    prev2, prev1 = 1, 1
    for i in range(1, len(s)):
        curr = 0
        if s[i] != '0':
            curr += prev1
        if 10 <= int(s[i-1:i+1]) <= 26:
            curr += prev2
        prev2, prev1 = prev1, curr
    return prev1
```
Time O(n), Space O(1). **Pattern:** dp(i) = dp(i-1) if current digit is non-zero (single digit decode) + dp(i-2) if the two-digit number is 10-26. Same shape as Fibonacci with different branching conditions.

---

### 10.5 Edge Cases

- **n = 0 or empty input:** ensure base cases handle this. `climb_stairs(0)` should return 1 (one way to stay at ground). `coin_change([], 0)` should return 0.
- **amount = 0 for Coin Change:** zero coins needed to make amount 0 — dp[0] = 0, not inf.
- **All same elements in LIS:** `length_of_lis([2,2,2])` = 1, not 3 (strictly increasing requires < not <=).
- **Single character strings for LCS/Edit Distance:** one char vs one char = compare directly.
- **Total sum is odd in Partition Equal Subset Sum:** immediately return False — impossible to split into two equal halves.
- **Word not breakable:** `word_break("a", ["b"])` should return False. Ensure dp array is initialized to False.
- **Negative numbers in coin amounts:** DP assumes non-negative amounts. If the problem allows negatives, a different approach is needed.
- **Very large amounts in Coin Change:** watch for O(amount) space — if amount is 10^6, this may be tight on memory.

### 10.6 Common Mistakes

1. **Wrong base case.** The most common error. For Fibonacci: dp(0) = 0, dp(1) = 1. For climbing stairs: dp(1) = 1, dp(2) = 2. State the base cases out loud before coding.
2. **Off-by-one in index bounds.** In 2D DP (LCS, Edit Distance), dp[0][j] and dp[i][0] represent empty-string base cases. A `+1` or `-1` error in indexing changes the entire result.
3. **Forgetting to initialize the DP table.** `dp = [0] * (n+1)` for counting problems, `dp = [float('inf')] * (n+1)` for minimization, `dp = [False] * (n+1)` for boolean reachability.
4. **Computing in the wrong order.** Bottom-up DP requires that when computing dp[i], all dp[i'] for i' < i are already computed. For 2D DP, the inner loop depends on the outer loop.
5. **Not space-optimizing when possible.** If dp[i] only depends on dp[i-1] and dp[i-2], you only need two variables, not an array. Mentioning this shows optimization awareness.
6. **Confusing subsequence vs substring.** Subsequence = characters can be non-contiguous (LCS). Substring = must be contiguous (Longest Palindromic Substring). The DP tables are shaped differently.
7. **Using memoization with wrong arguments.** The memo key must capture all state that affects the result. If you forget a parameter, cached results will be incorrect.
8. **Not pruning impossible states.** In knapsack, if capacity < 0 or index >= n, return immediately. Without these checks, you may access out-of-bounds indices.

### 10.7 Mock Interview Tips

- **State the recurrence BEFORE writing code.** "Let dp[i] be the minimum coins to make amount i. Then dp[i] = 1 + min(dp[i - c]) for each coin c where c <= i." This is the most important signal of DP competence.
- **Start with the brute-force recursion.** "The recursive solution is dp(i) = ... with base case dp(0) = 0. Let me add memoization." This shows your thought process and makes the transition to tabulation natural.
- **Draw the dependency graph.** For 1D DP, draw which cells depend on which. For 2D DP, draw a small grid and fill in a few cells by hand.
- **Mention time/space complexity explicitly.** "This is O(n * m) time for the 2D table and O(n * m) space, which I can optimize to O(m) space since I only need the previous row."
- **For follow-up questions,** be ready to adapt: "Can you do it in O(1) space?" asks for space optimization. "Can you reconstruct the actual solution (not just the count)?" asks for backtracking through the DP table.
- **Connect to known patterns.** "This is essentially a knapsack problem" or "This has the same shape as LCS" shows you can map new problems to familiar structures.

### 10.8 DP Pattern Decision Guide

When you encounter a new DP problem, use this decision tree:

**1D DP (single parameter i):**
- Is the state about "ending at position i"? -> Maximum Subarray, House Robber, LIS
- Is the state about "using first i elements"? -> Coin Change, Knapsack, Word Break
- Is the state about "transforming string A[0:i] to B[0:j]"? -> Move to 2D DP

**2D DP (two parameters i, j):**
- Are you comparing two sequences? -> LCS, Edit Distance, Interleaving String
- Are you filling a grid? -> Unique Paths, Minimum Path Sum, Maximal Square
- Are you choosing a pivot point? -> Burst Balloons, Matrix Chain Multiplication

**State machine DP (multiple states):**
- Buy/sell stock variants: state = {holding, not_holding, cooldown}
- Robot walking: state = {position, remaining_steps}
- Game theory: state = {whose_turn, current_position}

**Tree DP:**
- Process children first, combine results at parent
- Return a tuple: (value_if_included, value_if_excluded)
- Examples: House Robber III, Binary Tree Maximum Path Sum

**Interval DP:**
- Fill by increasing interval length
- Try every possible split point k in range (left, right)
- Examples: Burst Balloons, Matrix Chain Multiplication, Palindrome Partitioning

### 10.9 When to Use DP vs Greedy vs Binary Search

| Problem Type | DP | Greedy | Binary Search |
|---|---|---|---|
| Optimizing with constraints | Yes | If exchange argument holds | On answer space |
| Counting ways | Yes | No | No |
| Finding minimum/maximum | Yes | If local = global | On monotonic function |
| Overlapping subproblems | Yes | No | No |
| No future dependency | No | Yes | No |
| Monotonic feasibility | No | No | Yes |

**The key question:** does making the locally optimal choice at each step lead to a globally optimal answer? If yes, use greedy. If no (or you can't prove it), use DP. If the problem has a monotonic property ("if we can achieve X with k operations, we can also achieve it with k+1"), use binary search on the answer.
