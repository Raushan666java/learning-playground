// Pattern: Find Dip from Right, Swap, Reverse Suffix
// Problem: Next Permutation (LeetCode 31)

function nextPermutation(nums: number[]): void {
    let i = nums.length - 2

    while (i >= 0 && nums[i] >= nums[i + 1]) i--

    if (i >= 0) {
        let j = nums.length - 1
        while (nums[j] <= nums[i]) j--
        const tmp = nums[i]; nums[i] = nums[j]; nums[j] = tmp
    }

    let left = i + 1, right = nums.length - 1
    while (left < right) {
        const tmp = nums[left]; nums[left] = nums[right]; nums[right] = tmp
        left++; right--
    }
}

// Time: O(n), Space: O(1)

const arr1 = [1, 2, 3]
nextPermutation(arr1)
console.log(arr1) // [1, 3, 2]

const arr2 = [3, 2, 1]
nextPermutation(arr2)
console.log(arr2) // [1, 2, 3]

const arr3 = [1, 1, 5]
nextPermutation(arr3)
console.log(arr3) // [1, 5, 1]
