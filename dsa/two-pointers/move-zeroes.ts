// Pattern: Slow Pointer (Insertion Position)
// Problem: Move Zeroes (LeetCode 283)

function moveZeroes(nums: number[]): void {
    let pos = 0
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] !== 0) {
            const tmp = nums[i]
            nums[i] = nums[pos]
            nums[pos] = tmp
            pos++
        }
    }
}

// Time: O(n), Space: O(1)

const arr1 = [0, 1, 0, 3, 12]
moveZeroes(arr1)
console.log(arr1) // [1, 3, 12, 0, 0]

const arr2 = [0]
moveZeroes(arr2)
console.log(arr2) // [0]
