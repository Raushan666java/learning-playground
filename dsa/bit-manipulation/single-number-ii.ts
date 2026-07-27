// Pattern: Bit Count mod 3
// Problem: Single Number II (LeetCode 137)
// Time: O(n * 32), Space: O(1)

function singleNumberII(nums: number[]): number {
    let ones = 0, twos = 0
    for (const num of nums) {
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    }
    return ones
}

console.log(singleNumberII([2, 2, 3, 2]))       // 3
console.log(singleNumberII([0, 1, 0, 1, 0, 1, 99])) // 99
