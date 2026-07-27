// Pattern: DP 2D — Longest Common Subsequence
// Problem: Longest Common Subsequence (LeetCode 1143)
// Time: O(m*n), Space: O(m*n)

function longestCommonSubsequence(text1: string, text2: string): number {
    const m = text1.length, n = text2.length
    const dp: number[][] = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0))
    for (let i = 1; i <= m; i++) {
        for (let j = 1; j <= n; j++) {
            if (text1[i - 1] === text2[j - 1]) {
                dp[i][j] = 1 + dp[i - 1][j - 1]
            } else {
                dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1])
            }
        }
    }
    return dp[m][n]
}

console.log(longestCommonSubsequence('abcde', 'ace')) // 3
