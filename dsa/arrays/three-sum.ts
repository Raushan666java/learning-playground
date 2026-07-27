// Pattern: Sort + Two Pointers
// Problem: 3Sum (LeetCode 15)

function threeSum(nums: number[]): number[][] {
    const result: number[][] = []
    nums.sort((a, b) => a - b)

    for (let i = 0; i < nums.length - 2; i++) {
        if (i > 0 && nums[i] === nums[i - 1]) continue

        let left = i + 1
        let right = nums.length - 1
        const target = -nums[i]

        while (left < right) {
            const sum = nums[left] + nums[right]
            if (sum === target) {
                result.push([nums[i], nums[left], nums[right]])
                while (left < right && nums[left] === nums[left + 1]) left++
                while (left < right && nums[right] === nums[right - 1]) right--
                left++
                right--
            } else if (sum < target) left++
            else right--
        }
    }

    return result
}

// Time: O(n²), Space: O(log n) for sorting

console.log(threeSum([-1, 0, 1, 2, -1, -4])) // [[-1, -1, 2], [-1, 0, 1]]
console.log(threeSum([0, 1, 1]))             // []
console.log(threeSum([0, 0, 0]))             // [[0, 0, 0]]
