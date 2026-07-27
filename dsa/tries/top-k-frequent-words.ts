// Pattern: Trie + Heap
// Problem: Top K Frequent Words (LeetCode 692)
// Time: O(n * L + n log k), Space: O(n * L)

function topKFrequent(words: string[], k: number): string[] {
    const freq = new Map<string, number>()
    for (const w of words) freq.set(w, (freq.get(w) || 0) + 1)

    return [...freq.entries()]
        .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
        .slice(0, k)
        .map(e => e[0])
}

console.log(topKFrequent(["i","love","leetcode","i","love","coding"], 2)) // ["i", "love"]
console.log(topKFrequent(["the","day","is","sunny","the","the","the","sunny","is","is"], 4))
// ["the", "is", "sunny", "day"]
