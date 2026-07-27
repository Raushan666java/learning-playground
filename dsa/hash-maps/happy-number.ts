// Pattern: Cycle Detection with Set
// Problem: Happy Number (LeetCode 202)

function isHappy(n: number): boolean {
    const seen = new Set<number>()

    while (n !== 1 && !seen.has(n)) {
        seen.add(n)
        n = sumOfSquares(n)
    }

    return n === 1
}

function sumOfSquares(n: number): number {
    let sum = 0
    while (n > 0) {
        const digit = n % 10
        sum += digit * digit
        n = Math.floor(n / 10)
    }
    return sum
}

// Time: O(log n), Space: O(log n)

console.log(isHappy(19)) // true
console.log(isHappy(2))  // false
