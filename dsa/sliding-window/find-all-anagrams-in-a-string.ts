// Pattern: Fixed Window + Frequency Array
// Problem: Find All Anagrams in a String (LeetCode 438)

function findAnagrams(s: string, p: string): number[] {
    const result: number[] = []
    if (p.length > s.length) return result

    const pCount = new Array(26).fill(0)
    const sCount = new Array(26).fill(0)
    const aCode = 'a'.charCodeAt(0)

    for (let i = 0; i < p.length; i++) {
        pCount[p.charCodeAt(i) - aCode]++
        sCount[s.charCodeAt(i) - aCode]++
    }

    if (matches(sCount, pCount)) result.push(0)

    for (let i = p.length; i < s.length; i++) {
        sCount[s.charCodeAt(i) - aCode]++
        sCount[s.charCodeAt(i - p.length) - aCode]--
        if (matches(sCount, pCount)) result.push(i - p.length + 1)
    }

    return result
}

function matches(a: number[], b: number[]): boolean {
    for (let i = 0; i < 26; i++) {
        if (a[i] !== b[i]) return false
    }
    return true
}

// Time: O(n), Space: O(1)

console.log(findAnagrams("cbaebabacd", "abc")) // [0, 6]
console.log(findAnagrams("abab", "ab"))        // [0, 1, 2]
