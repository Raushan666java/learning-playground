// Pattern: Bitmask Enumeration (0..2^n)
// Problem: Subsets (LeetCode 78)
// Time: O(n * 2^n), Space: O(n * 2^n)

function subsets(nums: number[]): number[][] {
    const result: number[][] = []
    const n = nums.length
    for (let mask = 0; mask < (1 << n); mask++) {
        const subset: number[] = []
        for (let i = 0; i < n; i++) {
            if (mask & (1 << i)) subset.push(nums[i])
        }
        result.push(subset)
    }
    return result
}

console.log(subsets([1, 2, 3]))
// [[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]
