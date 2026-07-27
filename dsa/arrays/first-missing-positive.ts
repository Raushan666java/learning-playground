// Pattern: Cycle Sort (Index Placement)
// Problem: First Missing Positive (LeetCode 41)

function firstMissingPositive(nums: number[]): number {
    const n = nums.length
    for (let i = 0; i < n; i++) {
        while (nums[i] > 0 && nums[i] <= n && nums[nums[i] - 1] !== nums[i]) {
            const correctIdx = nums[i] - 1
            const tmp = nums[i]
            nums[i] = nums[correctIdx]
            nums[correctIdx] = tmp
        }
    }
    for (let i = 0; i < n; i++) {
        if (nums[i] !== i + 1) return i + 1
    }
    return n + 1
}

// Time: O(n), Space: O(1)

console.log(firstMissingPositive([1, 2, 0]))     // 3
console.log(firstMissingPositive([3, 4, -1, 1])) // 2
console.log(firstMissingPositive([7, 8, 9, 11, 12])) // 1
