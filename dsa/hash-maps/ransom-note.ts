// Pattern: Character Count (Magazine → Ransom)
// Problem: Ransom Note (LeetCode 383)

function canConstruct(ransomNote: string, magazine: string): boolean {
    const count = new Array(26).fill(0)
    const aCode = 'a'.charCodeAt(0)

    for (const ch of magazine) count[ch.charCodeAt(0) - aCode]++

    for (const ch of ransomNote) {
        const idx = ch.charCodeAt(0) - aCode
        if (count[idx] === 0) return false
        count[idx]--
    }

    return true
}

// Time: O(n + m), Space: O(1)

console.log(canConstruct("a", "b"))    // false
console.log(canConstruct("aa", "ab"))  // false
console.log(canConstruct("aa", "aab")) // true
