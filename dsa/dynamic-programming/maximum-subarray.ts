// Pattern: DP 1D — Kadane's Algorithm
// Problem: Maximum Subarray (LeetCode 53)
// Time: O(n), Space: O(1)

function maxSubArray(nums: number[]): number {
    let local = nums[0], global = nums[0]
    for (let i = 1; i < nums.length; i++) {
        local = Math.max(nums[i], local + nums[i])
        global = Math.max(global, local)
    }
    return global
}

console.log(maxSubArray([-2,1,-3,4,-1,2,1,-5,4])) // 6
