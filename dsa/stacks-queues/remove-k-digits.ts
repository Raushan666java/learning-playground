// Pattern: Monotonic Stack (Greedy)
// Problem: Remove K Digits (LeetCode 402)

function removeKdigits(num: string, k: number): string {
    const stack: string[] = []
    for (const digit of num) {
        while (k > 0 && stack.length && stack[stack.length - 1] > digit) {
            stack.pop()
            k--
        }
        stack.push(digit)
    }
    while (k > 0) { stack.pop(); k-- }
    const result = stack.join('').replace(/^0+/, '')
    return result || '0'
}

// Time: O(n), Space: O(n)

console.log(removeKdigits("1432219", 3)) // "1219"
console.log(removeKdigits("10200", 1))   // "200"
console.log(removeKdigits("10", 2))      // "0"
