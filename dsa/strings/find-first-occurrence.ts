// Pattern: Sliding Window / String Matching
// Problem: Find the Index of First Occurrence in a String (LeetCode 28)

function strStr(haystack: string, needle: string): number {
    const n = haystack.length
    const m = needle.length
    if (m === 0) return 0

    for (let i = 0; i <= n - m; i++) {
        let j = 0
        while (j < m && haystack[i + j] === needle[j]) j++
        if (j === m) return i
    }

    return -1
}

// Time: O(n * m) worst-case, Space: O(1)

console.log(strStr("sadbutsad", "sad")) // 0
console.log(strStr("leetcode", "leeto")) // -1
