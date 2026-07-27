// Pattern: Sliding Window (Middle Minimum)
// Problem: Maximum Points You Can Obtain from Cards (LeetCode 1423)

function maxScore(cardPoints: number[], k: number): number {
    const n = cardPoints.length
    const total = cardPoints.reduce((a, b) => a + b, 0)
    if (k === n) return total

    let windowSum = 0
    const keepLen = n - k
    for (let i = 0; i < keepLen; i++) windowSum += cardPoints[i]

    let minSum = windowSum
    for (let i = keepLen; i < n; i++) {
        windowSum += cardPoints[i] - cardPoints[i - keepLen]
        if (windowSum < minSum) minSum = windowSum
    }

    return total - minSum
}

// Time: O(n), Space: O(1)

console.log(maxScore([1, 2, 3, 4, 5, 6, 1], 3)) // 12
console.log(maxScore([2, 2, 2], 2))              // 4
console.log(maxScore([9, 7, 7, 9, 7, 7, 9], 7)) // 55
