// Pattern: Common Prefix of m and n Bits
// Problem: Bitwise AND of Numbers Range (LeetCode 201)
// Time: O(32), Space: O(1)

function rangeBitwiseAnd(left: number, right: number): number {
    let shift = 0
    while (left < right) {
        left >>= 1
        right >>= 1
        shift++
    }
    return left << shift
}

console.log(rangeBitwiseAnd(5, 7))  // 4
console.log(rangeBitwiseAnd(0, 0))  // 0
console.log(rangeBitwiseAnd(1, 1))  // 1
console.log(rangeBitwiseAnd(1, 2147483647)) // 0
