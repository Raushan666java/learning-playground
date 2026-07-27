// Pattern: Sliding Window with Frequency Counts
// Problem: Minimum Window Substring (LeetCode 76)

function minWindow(s: string, t: string): string {
    if (t.length > s.length) return ""

    const need = new Map<string, number>()
    for (const ch of t) need.set(ch, (need.get(ch) ?? 0) + 1)

    let left = 0, matched = 0, minStart = 0, minLen = Infinity
    const window = new Map<string, number>()

    for (let right = 0; right < s.length; right++) {
        const ch = s[right]
        if (need.has(ch)) {
            window.set(ch, (window.get(ch) ?? 0) + 1)
            if (window.get(ch)! === need.get(ch)!) matched++
        }

        while (matched === need.size) {
            const len = right - left + 1
            if (len < minLen) {
                minLen = len
                minStart = left
            }
            const leftCh = s[left]
            if (need.has(leftCh)) {
                if (window.get(leftCh)! === need.get(leftCh)!) matched--
                window.set(leftCh, window.get(leftCh)! - 1)
            }
            left++
        }
    }

    return minLen === Infinity ? "" : s.slice(minStart, minStart + minLen)
}

// Time: O(n + m), Space: O(n + m)

console.log(minWindow("ADOBECODEBANC", "ABC")) // "BANC"
console.log(minWindow("a", "a"))               // "a"
console.log(minWindow("a", "aa"))              // ""
