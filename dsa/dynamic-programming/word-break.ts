// Pattern: DP 1D — Word Break
// Problem: Word Break (LeetCode 139)
// Time: O(n^2), Space: O(n)

function wordBreak(s: string, wordDict: string[]): boolean {
    const wordSet = new Set(wordDict)
    const dp = new Array(s.length + 1).fill(false)
    dp[0] = true
    for (let i = 1; i <= s.length; i++) {
        for (let j = 0; j < i; j++) {
            if (dp[j] && wordSet.has(s.slice(j, i))) {
                dp[i] = true
                break
            }
        }
    }
    return dp[s.length]
}

console.log(wordBreak('leetcode', ['leet','code'])) // true
