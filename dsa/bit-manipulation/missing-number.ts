// Pattern: XOR Index + Value
// Problem: Missing Number (LeetCode 268)
// Time: O(n), Space: O(1)

function missingNumber(nums: number[]): number {
    let xor = nums.length
    for (let i = 0; i < nums.length; i++) xor ^= i ^ nums[i]
    return xor
}

console.log(missingNumber([3, 0, 1]))       // 2
console.log(missingNumber([0, 1]))          // 2
console.log(missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1])) // 8
