// Pattern: DP 1D — House Robber II (circular)
// Problem: House Robber II (LeetCode 213)
// Time: O(n), Space: O(1)

function robLinear(nums: number[]): number {
    let prev = 0, curr = 0
    for (const n of nums) {
        const tmp = curr
        curr = Math.max(curr, prev + n)
        prev = tmp
    }
    return curr
}

function robII(nums: number[]): number {
    if (nums.length === 1) return nums[0]
    return Math.max(robLinear(nums.slice(1)), robLinear(nums.slice(0, -1)))
}

console.log(robII([2,3,2])) // 3
