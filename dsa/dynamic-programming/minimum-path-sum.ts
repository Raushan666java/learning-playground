// Pattern: DP 2D — Minimum path sum in grid
// Problem: Minimum Path Sum (LeetCode 64)
// Time: O(m*n), Space: O(n)

function minPathSum(grid: number[][]): number {
    const m = grid.length, n = grid[0].length
    const dp = new Array(n).fill(0)
    dp[0] = grid[0][0]
    for (let j = 1; j < n; j++) dp[j] = dp[j - 1] + grid[0][j]
    for (let i = 1; i < m; i++) {
        dp[0] += grid[i][0]
        for (let j = 1; j < n; j++) {
            dp[j] = grid[i][j] + Math.min(dp[j], dp[j - 1])
        }
    }
    return dp[n - 1]
}

console.log(minPathSum([[1,3,1],[1,5,1],[4,2,1]])) // 7
