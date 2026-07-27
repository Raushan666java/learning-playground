// Pattern: Monotonic Stack + Greedy
// Problem: Remove Duplicate Letters (LeetCode 316)

function removeDuplicateLetters(s: string): string {
    const lastIndex: Record<string, number> = {}
    for (let i = 0; i < s.length; i++) {
        lastIndex[s[i]] = i
    }
    const seen = new Set<string>()
    const stack: string[] = []
    for (let i = 0; i < s.length; i++) {
        const ch = s[i]
        if (seen.has(ch)) continue
        while (stack.length && ch < stack[stack.length - 1] && i < lastIndex[stack[stack.length - 1]]) {
            seen.delete(stack.pop()!)
        }
        seen.add(ch)
        stack.push(ch)
    }
    return stack.join('')
}

// Time: O(n), Space: O(n)

console.log(removeDuplicateLetters("bcabc"))  // "abc"
console.log(removeDuplicateLetters("cbacdcbc")) // "acdb"
