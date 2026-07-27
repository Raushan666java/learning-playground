// Pattern: Trie of Reversed Words + Palindrome Check
// Problem: Palindrome Pairs (LeetCode 336)
// Time: O(n * L^2), Space: O(n * L)

class PalNode {
    children: Map<string, PalNode> = new Map()
    index: number = -1
    palSuffixIndices: number[] = []
}

function isPalindrome(s: string): boolean {
    let l = 0, r = s.length - 1
    while (l < r) if (s[l++] !== s[r--]) return false
    return true
}

function palindromePairs(words: string[]): number[][] {
    const root = new PalNode()
    const result: number[][] = []

    for (let i = 0; i < words.length; i++) {
        const rev = words[i].split('').reverse().join('')
        let node = root
        for (let j = 0; j < rev.length; j++) {
            const ch = rev[j]
            if (!node.children.has(ch)) node.children.set(ch, new PalNode())
            node = node.children.get(ch)!
            const suffix = rev.slice(j + 1)
            if (suffix && isPalindrome(suffix)) node.palSuffixIndices.push(i)
        }
        node.index = i
    }

    for (let i = 0; i < words.length; i++) {
        const word = words[i]
        let node = root
        for (let j = 0; j < word.length; j++) {
            if (node.index >= 0 && node.index !== i && isPalindrome(word.slice(j))) {
                result.push([i, node.index])
            }
            const ch = word[j]
            node = node.children.get(ch)!
            if (!node) break
        }
        if (!node) continue
        if (node.index >= 0 && node.index !== i) result.push([i, node.index])
        for (const idx of node.palSuffixIndices) {
            if (idx !== i) result.push([i, idx])
        }
    }
    return result
}

console.log(palindromePairs(["abcd","dcba","lls","s","sssll"]))
// [[0,1],[1,0],[3,2],[2,4]]
console.log(palindromePairs(["bat","tab","cat"]))
// [[0,1],[1,0]]
