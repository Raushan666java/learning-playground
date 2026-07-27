// Pattern: DP 1D — Combination Sum (unbounded knapSack)
// Problem: Combination Sum IV (LeetCode 377)
// Time: O(target * nums.length), Space: O(target)

function combinationSum4(nums: number[], target: number): number {
    const dp = new Array(target + 1).fill(0)
    dp[0] = 1
    for (let i = 1; i <= target; i++) {
        for (const n of nums) {
            if (n <= i) dp[i] += dp[i - n]
        }
    }
    return dp[target]
}

console.log(combinationSum4([1,2,3], 4)) // 7
