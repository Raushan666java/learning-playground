// Pattern: Monotonic Stack (Circular Array)
// Problem: Next Greater Element II (LeetCode 503)

function nextGreaterElements(nums: number[]): number[] {
    const n = nums.length
    const result = new Array(n).fill(-1)
    const stack: number[] = []
    for (let i = 0; i < 2 * n; i++) {
        const idx = i % n
        while (stack.length && nums[idx] > nums[stack[stack.length - 1]]) {
            const top = stack.pop()!
            result[top] = nums[idx]
        }
        if (i < n) stack.push(idx)
    }
    return result
}

// Time: O(n), Space: O(n)

console.log(nextGreaterElements([1, 2, 1]))
// [2, -1, 2]
console.log(nextGreaterElements([1, 2, 3, 4, 3]))
// [2, 3, 4, -1, 4]
