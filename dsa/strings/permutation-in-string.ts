// Pattern: Fixed Sliding Window + Char Frequency
// Problem: Permutation in String (LeetCode 567)

function checkInclusion(s1: string, s2: string): boolean {
    if (s1.length > s2.length) return false

    const count1 = new Array(26).fill(0)
    const count2 = new Array(26).fill(0)
    const aCode = 'a'.charCodeAt(0)

    for (let i = 0; i < s1.length; i++) {
        count1[s1.charCodeAt(i) - aCode]++
        count2[s2.charCodeAt(i) - aCode]++
    }

    if (matches(count1, count2)) return true

    for (let i = s1.length; i < s2.length; i++) {
        count2[s2.charCodeAt(i) - aCode]++
        count2[s2.charCodeAt(i - s1.length) - aCode]--
        if (matches(count1, count2)) return true
    }

    return false
}

function matches(a: number[], b: number[]): boolean {
    for (let i = 0; i < 26; i++) {
        if (a[i] !== b[i]) return false
    }
    return true
}

// Time: O(n), Space: O(1)

console.log(checkInclusion("ab", "eidbaooo")) // true
console.log(checkInclusion("ab", "eidboaoo")) // false
