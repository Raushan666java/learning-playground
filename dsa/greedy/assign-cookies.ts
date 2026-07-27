// Pattern: Greedy — Assign Cookies
// Problem: Assign Cookies (LeetCode 455)
// Time: O(n log n + m log m), Space: O(1)

function findContentChildren(g: number[], s: number[]): number {
    g.sort((a, b) => a - b)
    s.sort((a, b) => a - b)
    let i = 0, j = 0
    while (i < g.length && j < s.length) {
        if (s[j] >= g[i]) i++
        j++
    }
    return i
}

console.log(findContentChildren([1,2,3], [1,1])) // 1
