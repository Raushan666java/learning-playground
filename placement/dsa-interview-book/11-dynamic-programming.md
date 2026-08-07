## Chapter 10: Dynamic Programming

### 10.1 Theory — The Actual Skill Being Tested
DP is not "know 50 DP problems." It's: **identify overlapping subproblems + optimal substructure, write the recursive brute force first, then add memoization, then (optionally) convert to bottom-up.** The single biggest interview mistake is jumping straight to a DP table without first stating the recursive relation out loud. Always narrate: "Let dp(i) represent ___. The recurrence is dp(i) = ___ because ___."

**Company signal:** DP is the most feared and most senior-signaling chapter — Google, Amazon, and Meta lean on it heavily for Medium-Hard rounds. Getting the recursive relation right, out loud, before coding, is what actually separates strong candidates here — not typing speed.

### 10.2 Templates
```python
from functools import lru_cache

# Top-down memoization — usually the fastest to get right under pressure
def top_down_template(n):
    @lru_cache(maxsize=None)
    def dp(i):
        if i <= base_case:
            return base_value
        return combine(dp(i - 1), dp(i - 2))  # define per problem
    return dp(n)

# Bottom-up tabulation — 1D
def bottom_up_1d(n):
    dp = [0] * (n + 1)
    dp[0] = base_value
    for i in range(1, n + 1):
        dp[i] = combine(dp[i-1], ...)
    return dp[n]

# Bottom-up tabulation — 2D (strings/grids)
def bottom_up_2d(m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = combine(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

### 10.3 Full Solutions

**Problem 149: Climbing Stairs**
```python
def climb_stairs(n):
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b
```
Time O(n), Space O(1). **Recurrence:** dp(n) = dp(n-1) + dp(n-2) — Fibonacci in disguise.

---

**Problem 150: House Robber**
```python
def rob(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr
```
Time O(n), Space O(1). **Recurrence:** dp(i) = max(dp(i-1), dp(i-2) + nums[i]) — either skip this house or rob it.

---

**Problem 151: Coin Change (minimum coins)**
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
Time O(amount·coins), Space O(amount). **Recurrence:** dp(a) = 1 + min over all coins c of dp(a-c).

---

**Problem 152: Longest Increasing Subsequence**
```python
import bisect

def length_of_lis(nums):
    tails = []
    for n in nums:
        pos = bisect.bisect_left(tails, n)
        if pos == len(tails): tails.append(n)
        else: tails[pos] = n
    return len(tails)
```
Time O(n log n), Space O(n). **Pattern:** `tails[i]` = smallest tail value achievable for an increasing subsequence of length i+1 — binary search gives O(n log n) over the O(n²) DP version (know both; mention the O(n²) DP relation first, then optimize).

---

**Problem 153: Longest Common Subsequence**
```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```
Time O(m·n), Space O(m·n). **Recurrence:** if chars match, extend diagonal; else take the best of dropping one character from either string.

---

**Problem 154: Edit Distance**
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```
Time O(m·n), Space O(m·n). **Recurrence:** if chars match, no cost; else 1 + min(delete, insert, replace).

---

**Problem 155: 0/1 Knapsack**
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], values[i-1] + dp[i-1][w - weights[i-1]])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][capacity]
```
Time O(n·capacity), Space O(n·capacity). **The foundational knapsack pattern — Partition Equal Subset Sum, Target Sum, and Ones and Zeroes are all direct variations of this exact recurrence.**

---

**Problem 156: Word Break**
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
Time O(n²), Space O(n). **Recurrence:** dp(i) = True if any split point j exists where dp(j) is True and s[j:i] is a valid word.

---

**Problem 157: Longest Palindromic Subsequence**
```python
def longest_palindrome_subseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]
```
Time O(n²), Space O(n²). **Pattern:** interval DP — fill by increasing substring length, iterating i from the end.

---

**Problem 158: Burst Balloons (interval DP)**
```python
def max_coins(nums):
    balloons = [1] + nums + [1]
    n = len(balloons)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(n - length):
            right = left + length
            for k in range(left + 1, right):
                dp[left][right] = max(dp[left][right],
                    dp[left][k] + balloons[left]*balloons[k]*balloons[right] + dp[k][right])
    return dp[0][n-1]
```
Time O(n³), Space O(n²). **Pattern:** think of k as the LAST balloon burst in range (left, right) — this makes the subproblems independent, which is the key insight for this Hard-tier problem.

### 10.4 Quick-Fire List
159. Maximum Subarray (Kadane's) — see Ch.1 #11, also classifiable as 1D DP
160. Maximum Product Subarray — track running max AND min (handles sign flips)
161. Decode Ways — dp(i) = dp(i-1) [if valid single digit] + dp(i-2) [if valid two digit]
162. Perfect Squares — dp(n) = 1 + min over perfect squares ≤ n of dp(n - square)
163. Unique Paths — dp(i,j) = dp(i-1,j) + dp(i,j-1), grid DP
164. Minimum Path Sum — same grid shape, take min instead of sum
165. Triangle (min path sum) — bottom-up, dp(i,j) = min(dp(i+1,j), dp(i+1,j+1)) + triangle[i][j]
166. Partition Equal Subset Sum — knapsack variant, target = total_sum/2
167. Target Sum — knapsack variant, convert +/- assignment into a subset-sum problem
168. Best Time to Buy/Sell Stock with Cooldown — state machine DP (holding/not-holding/cooldown)
169. Best Time to Buy/Sell Stock with Transaction Fee — state machine DP, subtract fee on sell
170. House Robber III (tree DP) — DFS returning (rob_this_node, skip_this_node) tuple
171. Distinct Subsequences — 2D DP counting ways, similar shape to LCS but counting not matching
172. Interleaving String — 2D DP, dp(i,j) = can s1[:i]+s2[:j] interleave to form s3[:i+j]
173. Regular Expression Matching — 2D DP handling '.' and '*' wildcard cases
174. Maximum Profit in Job Scheduling — DP + binary search on sorted end times
175. Russian Doll Envelopes — sort + LIS pattern (reduces to Problem 152)

---
