// Pattern: DP 1D — House Robber
// Problem: House Robber (LeetCode 198)
// Time: O(n), Space: O(1)

function rob(nums: number[]): number {
    let prev = 0, curr = 0
    for (const n of nums) {
        const tmp = curr
        curr = Math.max(curr, prev + n)
        prev = tmp
    }
    return curr
}

console.log(rob([1,2,3,1])) // 4
