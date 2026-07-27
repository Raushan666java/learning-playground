// Pattern: Sliding Window + Last-Seen Index Map
// Problem: Longest Substring Without Repeating Characters (LeetCode 3)

function lengthOfLongestSubstring(s: string): number {
    const lastSeen = new Map<string, number>()
    let left = 0, maxLen = 0

    for (let right = 0; right < s.length; right++) {
        const ch = s[right]
        if (lastSeen.has(ch) && lastSeen.get(ch)! >= left) {
            left = lastSeen.get(ch)! + 1
        }
        lastSeen.set(ch, right)
        maxLen = Math.max(maxLen, right - left + 1)
    }

    return maxLen
}

// Time: O(n), Space: O(min(n, charset))

console.log(lengthOfLongestSubstring("abcabcbb")) // 3
console.log(lengthOfLongestSubstring("bbbbb"))    // 1
console.log(lengthOfLongestSubstring("pwwkew"))   // 3
