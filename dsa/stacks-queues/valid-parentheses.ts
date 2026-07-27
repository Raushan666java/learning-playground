// Pattern: Stack
// Problem: Valid Parentheses (LeetCode 20)

function isValid(s: string): boolean {
    const stack: string[] = []
    const map: Record<string, string> = { '(': ')', '{': '}', '[': ']' }
    for (const ch of s) {
        if (ch in map) {
            stack.push(ch)
        } else {
            const top = stack.pop()
            if (!top || map[top] !== ch) return false
        }
    }
    return stack.length === 0
}

// Time: O(n), Space: O(n)

console.log(isValid("()"))     // true
console.log(isValid("()[]{}")) // true
console.log(isValid("(]"))     // false
console.log(isValid("([)]"))   // false
console.log(isValid("{[]}"))   // true
