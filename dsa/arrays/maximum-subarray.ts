// Pattern: Kadane's Algorithm
// Problem: Maximum Subarray (LeetCode 53)

function maxSubArray(nums: number[]): number {
    let maxGlobal = nums[0]
    let maxLocal = nums[0]
    for (let i = 1; i < nums.length; i++) {
        maxLocal = Math.max(nums[i], maxLocal + nums[i])
        maxGlobal = Math.max(maxGlobal, maxLocal)
    }
    return maxGlobal
}

// Time: O(n), Space: O(1)

console.log(maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4])) // 6
console.log(maxSubArray([1]))                               // 1
console.log(maxSubArray([5, 4, -1, 7, 8]))                 // 23
