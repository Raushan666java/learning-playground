// Pattern: Trie + BFS for Longest Buildable Word
// Problem: Longest Word in Dictionary (LeetCode 720)
// Time: O(Σ n * L), Space: O(Σ n * L)

class TrieNode {
    children: (TrieNode | null)[] = new Array(26).fill(null)
    word: string = ''
}

function longestWord(words: string[]): string {
    const root = new TrieNode()
    for (const w of words) {
        let node = root
        for (const ch of w) {
            const i = ch.charCodeAt(0) - 97
            if (!node.children[i]) node.children[i] = new TrieNode()
            node = node.children[i]!
        }
        node.word = w
    }

    let result = ''
    const queue: TrieNode[] = [root]
    while (queue.length) {
        const node = queue.shift()!
        for (let i = 25; i >= 0; i--) {
            const child = node.children[i]
            if (child && child.word) {
                if (child.word.length > result.length || (child.word.length === result.length && child.word < result)) {
                    result = child.word
                }
                queue.push(child)
            }
        }
    }
    return result
}

console.log(longestWord(["w","wo","wor","worl","world"])) // "world"
console.log(longestWord(["a","banana","app","appl","ap","apply","apple"])) // "apple"
