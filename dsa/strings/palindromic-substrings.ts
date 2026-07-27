// Pattern: Expand Around Center (Count)
// Problem: Palindromic Substrings (LeetCode 647)

function countSubstrings(s: string): number {
    let count = 0

    for (let i = 0; i < s.length; i++) {
        count += expandCount(s, i, i)
        count += expandCount(s, i, i + 1)
    }

    return count
}

function expandCount(s: string, left: number, right: number): number {
    let count = 0
    while (left >= 0 && right < s.length && s[left] === s[right]) {
        count++
        left--
        right++
    }
    return count
}

// Time: O(n²), Space: O(1)

console.log(countSubstrings("abc"))  // 3  ("a", "b", "c")
console.log(countSubstrings("aaa"))  // 6  ("a","a","a","aa","aa","aaa")
