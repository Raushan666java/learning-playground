// Pattern: DP 1D — Longest Increasing Subsequence (patience sort)
// Problem: Longest Increasing Subsequence (LeetCode 300)
// Time: O(n log n), Space: O(n)

function lengthOfLIS(nums: number[]): number {
    const tails: number[] = []
    for (const x of nums) {
        let l = 0, r = tails.length
        while (l < r) {
            const m = (l + r) >> 1
            if (tails[m] < x) l = m + 1
            else r = m
        }
        tails[l] = x
    }
    return tails.length
}

console.log(lengthOfLIS([10,9,2,5,3,7,101,18])) // 4
