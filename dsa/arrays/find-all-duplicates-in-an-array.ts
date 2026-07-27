// Pattern: Index as Hash (Negate Visited)
// Problem: Find All Duplicates in an Array (LeetCode 442)

function findDuplicates(nums: number[]): number[] {
    const result: number[] = []
    for (const num of nums) {
        const idx = Math.abs(num) - 1
        if (nums[idx] < 0) result.push(Math.abs(num))
        else nums[idx] = -nums[idx]
    }
    return result
}

// Time: O(n), Space: O(1) (output array excluded)

console.log(findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) // [2, 3]
console.log(findDuplicates([1, 1, 2]))                 // [1]
