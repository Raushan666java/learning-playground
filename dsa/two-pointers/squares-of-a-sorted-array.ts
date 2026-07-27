// Pattern: Two Ends, Compare Absolute Values
// Problem: Squares of a Sorted Array (LeetCode 977)

function sortedSquares(nums: number[]): number[] {
    const n = nums.length
    const result: number[] = new Array(n)
    let left = 0, right = n - 1

    for (let i = n - 1; i >= 0; i--) {
        if (Math.abs(nums[left]) > Math.abs(nums[right])) {
            result[i] = nums[left] * nums[left]
            left++
        } else {
            result[i] = nums[right] * nums[right]
            right--
        }
    }

    return result
}

// Time: O(n), Space: O(n)

console.log(sortedSquares([-4, -1, 0, 3, 10])) // [0, 1, 9, 16, 100]
console.log(sortedSquares([-7, -3, 2, 3, 11])) // [4, 9, 9, 49, 121]
