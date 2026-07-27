// Pattern: XOR (Duplicates Cancel)
// Problem: Single Number (LeetCode 136)

function singleNumber(nums: number[]): number {
    let result = 0
    for (const num of nums) result ^= num
    return result
}

// Time: O(n), Space: O(1)

console.log(singleNumber([2, 2, 1]))       // 1
console.log(singleNumber([4, 1, 2, 1, 2])) // 4
console.log(singleNumber([1]))             // 1
