// Pattern: Sliding Window with Distinct Count
// Problem: Longest Substring with At Most K Distinct Characters (LeetCode 340)

function lengthOfLongestSubstringKDistinct(s: string, k: number): number {
    if (k === 0) return 0

    const count = new Map<string, number>()
    let left = 0, maxLen = 0

    for (let right = 0; right < s.length; right++) {
        count.set(s[right], (count.get(s[right]) ?? 0) + 1)

        while (count.size > k) {
            const leftCh = s[left]
            count.set(leftCh, count.get(leftCh)! - 1)
            if (count.get(leftCh) === 0) count.delete(leftCh)
            left++
        }

        maxLen = Math.max(maxLen, right - left + 1)
    }

    return maxLen
}

// Time: O(n), Space: O(k)

console.log(lengthOfLongestSubstringKDistinct("eceba", 2)) // 3
console.log(lengthOfLongestSubstringKDistinct("aa", 1))    // 2
