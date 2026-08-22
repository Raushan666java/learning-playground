# Dynamic Programming - 15 Essential Problems (Python)

# 1. Climbing Stairs (LeetCode 70)
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

# 2. Coin Change (LeetCode 322)
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], 1 + dp[i - coin])
    return dp[amount] if dp[amount] != float('inf') else -1

# 3. Longest Increasing Subsequence (LeetCode 300)
def length_of_lis(nums):
    import bisect
    tails = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)

# 4. Maximum Subarray (LeetCode 53)
def max_subarray(nums):
    max_sum = curr_sum = nums[0]
    for num in nums[1:]:
        curr_sum = max(num, curr_sum + num)
        max_sum = max(max_sum, curr_sum)
    return max_sum

# 5. House Robber (LeetCode 198)
def rob(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    prev2, prev1 = 0, 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1

# 6. House Robber II (LeetCode 213)
def rob_ii(nums):
    def rob_range(start, end):
        prev2, prev1 = 0, 0
        for i in range(start, end + 1):
            prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
        return prev1
    
    if len(nums) == 1:
        return nums[0]
    return max(rob_range(0, len(nums) - 2), rob_range(1, len(nums) - 1))

# 7. Longest Common Subsequence (LeetCode 1143)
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

# 8. Edit Distance (LeetCode 72)
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]

# 9. Unique Paths (LeetCode 62)
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]

# 10. Minimum Path Sum (LeetCode 64)
def min_path_sum(grid):
    m, n = len(grid), len(grid[0])
    for i in range(1, m):
        grid[i][0] += grid[i-1][0]
    for j in range(1, n):
        grid[0][j] += grid[0][j-1]
    for i in range(1, m):
        for j in range(1, n):
            grid[i][j] += min(grid[i-1][j], grid[i][j-1])
    return grid[m-1][n-1]

# 11. Word Break (LeetCode 139)
def word_break(s, word_dict):
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for word in word_dict:
            if i >= len(word) and dp[i - len(word)] and s[i-len(word):i] == word:
                dp[i] = True
                break
    return dp[n]

# 12. Decode Ways (LeetCode 91)
def num_decodings(s):
    if not s or s[0] == '0':
        return 0
    n = len(s)
    prev2, prev1 = 1, 1
    for i in range(2, n + 1):
        curr = 0
        if 1 <= int(s[i-1:i]) <= 9:
            curr += prev1
        if 10 <= int(s[i-2:i]) <= 26:
            curr += prev2
        prev2, prev1 = prev1, curr
    return prev1

# 13. Maximum Product Subarray (LeetCode 152)
def max_product(nums):
    result = max_val = min_val = nums[0]
    for num in nums[1:]:
        candidates = (num, max_val * num, min_val * num)
        max_val, min_val = max(candidates), min(candidates)
        result = max(result, max_val)
    return result

# 14. Combination Sum IV (LeetCode 377)
def combination_sum4(nums, target):
    dp = [0] * (target + 1)
    dp[0] = 1
    for i in range(1, target + 1):
        for num in nums:
            if i >= num:
                dp[i] += dp[i - num]
    return dp[target]

# 15. Perfect Squares (LeetCode 279)
def num_squares(n):
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            dp[i] = min(dp[i], dp[i - j*j] + 1)
            j += 1
    return dp[n]

# Test all
if __name__ == "__main__":
    print("Climb Stairs:", climb_stairs(5))
    print("Coin Change:", coin_change([1,2,5], 11))
    print("LIS:", length_of_lis([10,9,2,5,3,7,101,18]))
    print("House Robber:", rob([1,2,3,1]))
    print("LCS:", longest_common_subsequence("abcde", "ace"))
    print("Edit Distance:", min_distance("horse", "ros"))
    print("Unique Paths:", unique_paths(3, 7))
    print("Word Break:", word_break("leetcode", ["leet", "code"]))
    print("Num Decodings:", num_decodings("226"))
