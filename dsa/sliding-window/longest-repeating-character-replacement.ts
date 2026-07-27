// Pattern: Sliding Window with Max Frequency
// Problem: Longest Repeating Character Replacement (LeetCode 424)

function characterReplacement(s: string, k: number): number {
    const count = new Map<string, number>()
    let left = 0, maxFreq = 0, maxLen = 0

    for (let right = 0; right < s.length; right++) {
        const ch = s[right]
        count.set(ch, (count.get(ch) ?? 0) + 1)
        maxFreq = Math.max(maxFreq, count.get(ch)!)

        const windowLen = right - left + 1
        if (windowLen - maxFreq > k) {
            count.set(s[left], count.get(s[left])! - 1)
            left++
        }

        maxLen = Math.max(maxLen, right - left + 1)
    }

    return maxLen
}

// Time: O(n), Space: O(1)

console.log(characterReplacement("ABAB", 2))     // 4
console.log(characterReplacement("AABABBA", 1))  // 4
