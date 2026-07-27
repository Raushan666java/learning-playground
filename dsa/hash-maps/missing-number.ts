// Pattern: Sum Formula or XOR
// Problem: Missing Number (LeetCode 268)

function missingNumber(nums: number[]): number {
    const n = nums.length
    let xor = 0
    for (let i = 0; i <= n; i++) xor ^= i
    for (const num of nums) xor ^= num
    return xor
}

// Time: O(n), Space: O(1)

console.log(missingNumber([3, 0, 1]))       // 2
console.log(missingNumber([0, 1]))          // 2
console.log(missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1])) // 8
