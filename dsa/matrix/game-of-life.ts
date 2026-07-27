// Pattern: In-Place 2-Bit Encoding
// Problem: Game of Life (LeetCode 289)
// Time: O(m * n), Space: O(1)

function gameOfLife(board: number[][]): void {
    const rows = board.length, cols = board[0].length
    const dirs = [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]]

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            let live = 0
            for (const [dr, dc] of dirs) {
                const nr = r + dr, nc = c + dc
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && (board[nr][nc] & 1)) live++
            }
            if ((board[r][c] & 1) && (live === 2 || live === 3)) board[r][c] |= 2
            if (!(board[r][c] & 1) && live === 3) board[r][c] |= 2
        }
    }

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            board[r][c] >>= 1
        }
    }
}

const board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
gameOfLife(board)
console.log(board) // [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
