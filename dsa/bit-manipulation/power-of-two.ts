// Pattern: n > 0 && (n & (n-1)) === 0
// Problem: Power of Two (LeetCode 231)
// Time: O(1), Space: O(1)

function isPowerOfTwo(n: number): boolean {
    return n > 0 && (n & (n - 1)) === 0
}

console.log(isPowerOfTwo(1))  // true
console.log(isPowerOfTwo(16)) // true
console.log(isPowerOfTwo(3))  // false
console.log(isPowerOfTwo(0))  // false
