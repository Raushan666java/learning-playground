// Pattern: DP 2D — Grid paths
// Problem: Unique Paths (LeetCode 62)
// Time: O(m*n), Space: O(n)

function uniquePaths(m: number, n: number): number {
    const dp = new Array(n).fill(1)
    for (let i = 1; i < m; i++) {
        for (let j = 1; j < n; j++) {
            dp[j] += dp[j - 1]
        }
    }
    return dp[n - 1]
}

console.log(uniquePaths(3, 7)) // 28
