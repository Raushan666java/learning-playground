// Pattern: Backtracking — N-Queens
// Problem: N-Queens (LeetCode 51)
// Time: O(n!), Space: O(n^2)

function solveNQueens(n: number): string[][] {
    const result: string[][] = []
    const board: string[] = new Array(n).fill('.'.repeat(n))
    const cols = new Set<number>()
    const diag1 = new Set<number>()
    const diag2 = new Set<number>()

    function backtrack(row: number): void {
        if (row === n) {
            result.push([...board])
            return
        }
        for (let col = 0; col < n; col++) {
            if (cols.has(col) || diag1.has(row - col) || diag2.has(row + col)) continue
            const arr = board[row].split('')
            arr[col] = 'Q'
            board[row] = arr.join('')
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            backtrack(row + 1)
            cols.delete(col); diag1.delete(row - col); diag2.delete(row + col)
            arr[col] = '.'
            board[row] = arr.join('')
        }
    }
    backtrack(0)
    return result
}

console.log(solveNQueens(4))
