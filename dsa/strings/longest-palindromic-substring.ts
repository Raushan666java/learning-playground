// Pattern: Expand Around Center
// Problem: Longest Palindromic Substring (LeetCode 5)

function longestPalindrome(s: string): string {
    if (s.length < 2) return s

    let start = 0, maxLen = 0

    for (let i = 0; i < s.length; i++) {
        const len1 = expand(s, i, i)
        const len2 = expand(s, i, i + 1)
        const len = Math.max(len1, len2)

        if (len > maxLen) {
            maxLen = len
            start = i - Math.floor((len - 1) / 2)
        }
    }

    return s.slice(start, start + maxLen)
}

function expand(s: string, left: number, right: number): number {
    while (left >= 0 && right < s.length && s[left] === s[right]) {
        left--
        right++
    }
    return right - left - 1
}

// Time: O(n²), Space: O(1)

console.log(longestPalindrome("babad")) // "bab" or "aba"
console.log(longestPalindrome("cbbd"))  // "bb"
