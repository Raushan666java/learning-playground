// Pattern: DP 1D — Decode Ways (Fibonacci-like)
// Problem: Decode Ways (LeetCode 91)
// Time: O(n), Space: O(1)

function numDecodings(s: string): number {
    if (s[0] === '0') return 0
    let a = 1, b = 1
    for (let i = 1; i < s.length; i++) {
        let cur = 0
        const one = +s[i]
        const two = +(s[i - 1] + s[i])
        if (one >= 1) cur += b
        if (two >= 10 && two <= 26) cur += a
        a = b
        b = cur
    }
    return b
}

console.log(numDecodings('226')) // 3
