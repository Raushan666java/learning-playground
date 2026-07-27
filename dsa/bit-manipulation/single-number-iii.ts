// Pattern: XOR → Diff Bit → Group XOR
// Problem: Single Number III (LeetCode 260)
// Time: O(n), Space: O(1)

function singleNumberIII(nums: number[]): number[] {
    let xor = 0
    for (const num of nums) xor ^= num
    const diff = xor & (-xor)
    let a = 0, b = 0
    for (const num of nums) {
        if (num & diff) a ^= num
        else b ^= num
    }
    return [a, b]
}

console.log(singleNumberIII([1, 2, 1, 3, 2, 5])) // [3, 5] in any order
console.log(singleNumberIII([-1, 0]))              // [-1, 0]
