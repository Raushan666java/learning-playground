// Pattern: Trie of Patterns / Two-Pointer Matching
// Problem: Camelcase Matching (LeetCode 1023)
// Time: O(Σ queries * max(L)), Space: O(1)

function camelMatch(queries: string[], pattern: string): boolean[] {
    return queries.map(q => {
        let pi = 0
        for (const ch of q) {
            if (pi < pattern.length && ch === pattern[pi]) pi++
            else if (ch >= 'A' && ch <= 'Z') return false
        }
        return pi === pattern.length
    })
}

console.log(camelMatch(["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], "FB"))
// [true, false, true, true, false]
console.log(camelMatch(["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], "FoBa"))
// [true, false, true, false, false]
