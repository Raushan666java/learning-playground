// Pattern: DP — dp[i] = dp[i >> 1] + (i & 1)
// Problem: Counting Bits (LeetCode 338)
// Time: O(n), Space: O(n)

function countBits(n: number): number[] {
    const dp: number[] = [0]
    for (let i = 1; i <= n; i++) {
        dp[i] = dp[i >> 1] + (i & 1)
    }
    return dp
}

console.log(countBits(2))  // [0, 1, 1]
console.log(countBits(5))  // [0, 1, 1, 2, 1, 2]
