// Pattern: Dutch National Flag (Three Pointers)
// Problem: Sort Colors (LeetCode 75)

function sortColors(nums: number[]): void {
    let low = 0, mid = 0, high = nums.length - 1

    while (mid <= high) {
        if (nums[mid] === 0) {
            const tmp = nums[low]; nums[low] = nums[mid]; nums[mid] = tmp
            low++; mid++
        } else if (nums[mid] === 1) {
            mid++
        } else {
            const tmp = nums[mid]; nums[mid] = nums[high]; nums[high] = tmp
            high--
        }
    }
}

// Time: O(n), Space: O(1)

const arr1 = [2, 0, 2, 1, 1, 0]
sortColors(arr1)
console.log(arr1) // [0, 0, 1, 1, 2, 2]

const arr2 = [2, 0, 1]
sortColors(arr2)
console.log(arr2) // [0, 1, 2]
