// Pattern: Hash Sets for Row/Col/Box
// Problem: Valid Sudoku (LeetCode 36)
// Time: O(9²), Space: O(9²)

function isValidSudoku(board: string[][]): boolean {
    const rows: Set<string>[] = Array.from({ length: 9 }, () => new Set())
    const cols: Set<string>[] = Array.from({ length: 9 }, () => new Set())
    const boxes: Set<string>[] = Array.from({ length: 9 }, () => new Set())

    for (let r = 0; r < 9; r++) {
        for (let c = 0; c < 9; c++) {
            const val = board[r][c]
            if (val === '.') continue
            const b = 3 * Math.floor(r / 3) + Math.floor(c / 3)
            if (rows[r].has(val) || cols[c].has(val) || boxes[b].has(val)) return false
            rows[r].add(val)
            cols[c].add(val)
            boxes[b].add(val)
        }
    }
    return true
}

const valid = [
    ['5','3','.','.','7','.','.','.','.'],
    ['6','.','.','1','9','5','.','.','.'],
    ['.','9','8','.','.','.','.','6','.'],
    ['8','.','.','.','6','.','.','.','3'],
    ['4','.','.','8','.','3','.','.','1'],
    ['7','.','.','.','2','.','.','.','6'],
    ['.','6','.','.','.','.','2','8','.'],
    ['.','.','.','4','1','9','.','.','5'],
    ['.','.','.','.','8','.','.','7','9']
]
console.log(isValidSudoku(valid)) // true
