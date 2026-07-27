// Pattern: Monotonic Stack
// Problem: Daily Temperatures (LeetCode 739)

function dailyTemperatures(temperatures: number[]): number[] {
    const n = temperatures.length
    const result = new Array(n).fill(0)
    const stack: number[] = []
    for (let i = 0; i < n; i++) {
        while (stack.length && temperatures[i] > temperatures[stack[stack.length - 1]]) {
            const idx = stack.pop()!
            result[idx] = i - idx
        }
        stack.push(i)
    }
    return result
}

// Time: O(n), Space: O(n)

console.log(dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))
// [1, 1, 4, 2, 1, 1, 0, 0]
console.log(dailyTemperatures([30, 40, 50, 60]))
// [1, 1, 1, 0]
console.log(dailyTemperatures([30, 60, 90]))
// [1, 1, 0]
