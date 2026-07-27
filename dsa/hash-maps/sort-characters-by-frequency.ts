// Pattern: Frequency Map, Sort by Value
// Problem: Sort Characters By Frequency (LeetCode 451)

function frequencySort(s: string): string {
    const freq = new Map<string, number>()
    for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0) + 1)

    const sorted = [...freq.entries()].sort((a, b) => b[1] - a[1])

    let result = ""
    for (const [ch, count] of sorted) result += ch.repeat(count)

    return result
}

// Time: O(n log n), Space: O(n)

console.log(frequencySort("tree"))   // "eert" or "eetr"
console.log(frequencySort("cccaaa")) // "aaaccc" or "cccaaa"
console.log(frequencySort("Aabb"))   // "bbAa" or "bbaA"
