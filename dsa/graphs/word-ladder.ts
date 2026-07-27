// Pattern: Graphs — BFS (shortest path in unweighted graph)
// Problem: Word Ladder (LeetCode 127)
// Time: O(N * L * 26), Space: O(N) where N = wordList length, L = word length

function ladderLength(beginWord: string, endWord: string, wordList: string[]): number {
    const wordSet = new Set(wordList)
    if (!wordSet.has(endWord)) return 0
    const q: [string, number][] = [[beginWord, 1]]
    let head = 0
    while (head < q.length) {
        const [word, steps] = q[head++]
        if (word === endWord) return steps
        for (let i = 0; i < word.length; i++) {
            for (let c = 97; c <= 122; c++) {
                const next = word.slice(0, i) + String.fromCharCode(c) + word.slice(i + 1)
                if (wordSet.has(next) && next !== word) {
                    wordSet.delete(next)
                    q.push([next, steps + 1])
                }
            }
        }
    }
    return 0
}

console.log(ladderLength('hit', 'cog', ['hot','dot','dog','lot','log','cog'])) // 5
