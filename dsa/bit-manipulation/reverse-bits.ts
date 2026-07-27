// Pattern: Bit Extraction + Build
// Problem: Reverse Bits (LeetCode 190)
// Time: O(32), Space: O(1)

function reverseBits(n: number): number {
    let result = 0
    for (let i = 0; i < 32; i++) {
        result = (result << 1) | (n & 1)
        n >>>= 1
    }
    return result >>> 0
}

console.log(reverseBits(0b00000010100101000001111010011100)) // 964176192 (00111001011110000010100101000000)
console.log(reverseBits(0b11111111111111111111111111111101)) // 3221225471 (10111111111111111111111111111111)
