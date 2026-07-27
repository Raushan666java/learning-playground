// Pattern: Backtracking — Word Search (DFS on board)
// Problem: Word Search (LeetCode 79)
// Time: O(m*n * 3^L) where L = word length, Space: O(L)

function exist(board: string[][], word: string): boolean {
    for (let r = 0; r < board.length; r++) {
        for (let c = 0; c < board[0].length; c++) {
            if (dfs(board, word, r, c, 0)) return true
        }
    }
    return false
}

function dfs(board: string[][], word: string, r: number, c: number, i: number): boolean {
    if (i === word.length) return true
    if (r < 0 || r >= board.length || c < 0 || c >= board[0].length || board[r][c] !== word[i]) return false
    const tmp = board[r][c]
    board[r][c] = '#'
    const found = dfs(board, word, r - 1, c, i + 1)
        || dfs(board, word, r + 1, c, i + 1)
        || dfs(board, word, r, c - 1, i + 1)
        || dfs(board, word, r, c + 1, i + 1)
    board[r][c] = tmp
    return found
}

console.log(exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCCED')) // true
