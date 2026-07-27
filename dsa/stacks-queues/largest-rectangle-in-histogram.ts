// Pattern: Monotonic Stack
// Problem: Largest Rectangle in Histogram (LeetCode 84)

function largestRectangleArea(heights: number[]): number {
    const stack: number[] = []
    let maxArea = 0
    const h = [...heights, 0]
    for (let i = 0; i < h.length; i++) {
        while (stack.length && h[i] < h[stack[stack.length - 1]]) {
            const height = h[stack.pop()!]
            const width = stack.length === 0 ? i : i - stack[stack.length - 1] - 1
            maxArea = Math.max(maxArea, height * width)
        }
        stack.push(i)
    }
    return maxArea
}

// Time: O(n), Space: O(n)

console.log(largestRectangleArea([2, 1, 5, 6, 2, 3])) // 10
console.log(largestRectangleArea([2, 4]))             // 4
