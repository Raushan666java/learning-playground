// Pattern: Trie or Vertical Scan
// Problem: Longest Common Prefix (LeetCode 14)
// Time: O(n * m), Space: O(1)

function longestCommonPrefix(strs: string[]): string {
    if (!strs.length) return ''
    for (let i = 0; i < strs[0].length; i++) {
        const ch = strs[0][i]
        for (let j = 1; j < strs.length; j++) {
            if (i === strs[j].length || strs[j][i] !== ch) return strs[0].slice(0, i)
        }
    }
    return strs[0]
}

console.log(longestCommonPrefix(["flower","flow","flight"])) // "fl"
console.log(longestCommonPrefix(["dog","racecar","car"]))    // ""
