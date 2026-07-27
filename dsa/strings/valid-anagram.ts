// Pattern: Character Count Map
// Problem: Valid Anagram (LeetCode 242)

function isAnagram(s: string, t: string): boolean {
    if (s.length !== t.length) return false

    const count: number[] = new Array(26).fill(0)
    const aCode = 'a'.charCodeAt(0)

    for (let i = 0; i < s.length; i++) {
        count[s.charCodeAt(i) - aCode]++
        count[t.charCodeAt(i) - aCode]--
    }

    return count.every(c => c === 0)
}

// Time: O(n), Space: O(1)

console.log(isAnagram("anagram", "nagaram")) // true
console.log(isAnagram("rat", "car"))         // false
