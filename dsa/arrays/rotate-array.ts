// Pattern: Array Reversal
// Problem: Rotate Array (LeetCode 189)

function rotate(nums: number[], k: number): void {
    const n = nums.length
    k = k % n
    reverse(nums, 0, n - 1)
    reverse(nums, 0, k - 1)
    reverse(nums, k, n - 1)
}

function reverse(nums: number[], left: number, right: number): void {
    while (left < right) {
        const tmp = nums[left]
        nums[left] = nums[right]
        nums[right] = tmp
        left++
        right--
    }
}

// Time: O(n), Space: O(1)

const arr1 = [1, 2, 3, 4, 5, 6, 7]
rotate(arr1, 3)
console.log(arr1) // [5, 6, 7, 1, 2, 3, 4]

const arr2 = [-1, -100, 3, 99]
rotate(arr2, 2)
console.log(arr2) // [3, 99, -1, -100]
