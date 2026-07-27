// Pattern: Stack (Counts + Partial Strings)
// Problem: Decode String (LeetCode 394)

function decodeString(s: string): string {
    const countStack: number[] = []
    const strStack: string[] = []
    let currStr = ""
    let currNum = 0

    for (const ch of s) {
        if (ch >= '0' && ch <= '9') {
            currNum = currNum * 10 + (ch.charCodeAt(0) - 48)
        } else if (ch === '[') {
            countStack.push(currNum)
            strStack.push(currStr)
            currStr = ""
            currNum = 0
        } else if (ch === ']') {
            const repeat = countStack.pop()!
            const prevStr = strStack.pop()!
            currStr = prevStr + currStr.repeat(repeat)
        } else {
            currStr += ch
        }
    }

    return currStr
}

// Time: O(n * k), Space: O(n)
// where k = max repeat count, n = encoded length

console.log(decodeString("3[a]2[bc]"))    // "aaabcbc"
console.log(decodeString("3[a2[c]]"))     // "accaccacc"
console.log(decodeString("2[abc]3[cd]ef")) // "abcabccdcdcdef"
