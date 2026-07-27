// Pattern: Bitwise Add (XOR + Carry)
// Problem: Sum of Two Integers (LeetCode 371)
// Time: O(32), Space: O(1)

function getSum(a: number, b: number): number {
    while (b !== 0) {
        const carry = (a & b) << 1
        a ^= b
        b = carry
    }
    return a
}

console.log(getSum(1, 2))   // 3
console.log(getSum(2, 3))   // 5
console.log(getSum(-1, 1))  // 0
