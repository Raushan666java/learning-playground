// Pattern: n & (n-1) Clears LSB
// Problem: Number of 1 Bits (LeetCode 191)
// Time: O(k) where k = number of set bits, Space: O(1)

function hammingWeight(n: number): number {
    let count = 0
    while (n) {
        n &= n - 1
        count++
    }
    return count
}

console.log(hammingWeight(0b00000000000000000000000000001011)) // 3
console.log(hammingWeight(0b00000000000000000000000010000000)) // 1
console.log(hammingWeight(0b11111111111111111111111111111101)) // 31
