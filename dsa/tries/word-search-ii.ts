// Pattern: Trie + Backtracking (Board DFS)
// Problem: Word Search II (LeetCode 212)
// Time: O(m * n * 4^L), Space: O(Σ words * L)

class TrieNode {
    children: Map<string, TrieNode> = new Map()
    word: string | null = null
}

function findWords(board: string[][], words: string[]): string[] {
    const root = new TrieNode()
    for (const w of words) {
        let node = root
        for (const ch of w) {
            if (!node.children.has(ch)) node.children.set(ch, new TrieNode())
            node = node.children.get(ch)!
        }
        node.word = w
    }

    const result: string[] = []
    const rows = board.length, cols = board[0].length

    function dfs(r: number, c: number, node: TrieNode): void {
        const ch = board[r][c]
        const child = node.children.get(ch)
        if (!child) return
        if (child.word) {
            result.push(child.word)
            child.word = null
        }
        board[r][c] = '#'
        for (const [dr, dc] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
            const nr = r + dr, nc = c + dc
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && board[nr][nc] !== '#') {
                dfs(nr, nc, child)
            }
        }
        board[r][c] = ch
    }

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            dfs(r, c, root)
        }
    }
    return result
}

const board = [
    ['o','a','a','n'],
    ['e','t','a','e'],
    ['i','h','k','r'],
    ['i','f','l','v']
]
const words = ["oath","pea","eat","rain"]
console.log(findWords(board, words)) // ["oath", "eat"]
