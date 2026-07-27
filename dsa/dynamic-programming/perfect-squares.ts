// Pattern: DP 1D — Perfect Squares (coin change variant)
// Problem: Perfect Squares (LeetCode 279)
// Time: O(n * sqrt(n)), Space: O(n)

function numSquares(n: number): number {
    const dp = new Array(n + 1).fill(Infinity)
    dp[0] = 0
    for (let i = 1; i <= n; i++) {
        for (let j = 1; j * j <= i; j++) {
            dp[i] = Math.min(dp[i], 1 + dp[i - j * j])
        }
    }
    return dp[n]
}

console.log(numSquares(12)) // 3 (4+4+4)
