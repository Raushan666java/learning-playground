// Pattern: DP 1D — Fibonacci-style
// Problem: Climbing Stairs (LeetCode 70)
// Time: O(n), Space: O(1)

function climbStairs(n: number): number {
    if (n <= 2) return n
    let a = 1, b = 2
    for (let i = 3; i <= n; i++) {
        const c = a + b
        a = b
        b = c
    }
    return b
}

console.log(climbStairs(5)) // 8
