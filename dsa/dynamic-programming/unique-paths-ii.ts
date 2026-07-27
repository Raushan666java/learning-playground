// Pattern: DP 2D — Grid paths with obstacles
// Problem: Unique Paths II (LeetCode 63)
// Time: O(m*n), Space: O(n)

function uniquePathsWithObstacles(obstacleGrid: number[][]): number {
    const n = obstacleGrid[0].length
    const dp = new Array(n).fill(0)
    dp[0] = obstacleGrid[0][0] === 0 ? 1 : 0
    for (let i = 0; i < obstacleGrid.length; i++) {
        for (let j = 0; j < n; j++) {
            if (obstacleGrid[i][j] === 1) {
                dp[j] = 0
            } else if (j > 0) {
                dp[j] += dp[j - 1]
            }
        }
    }
    return dp[n - 1]
}

console.log(uniquePathsWithObstacles([[0,0,0],[0,1,0],[0,0,0]])) // 2
