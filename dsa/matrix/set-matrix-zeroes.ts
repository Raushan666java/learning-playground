// Pattern: In-Place Markers (First Row/Col)
// Problem: Set Matrix Zeroes (LeetCode 73)
// Time: O(m * n), Space: O(1)

function setZeroes(matrix: number[][]): void {
    const rows = matrix.length, cols = matrix[0].length
    let firstRowZero = false, firstColZero = false

    for (let c = 0; c < cols; c++) if (matrix[0][c] === 0) firstRowZero = true
    for (let r = 0; r < rows; r++) if (matrix[r][0] === 0) firstColZero = true

    for (let r = 1; r < rows; r++) {
        for (let c = 1; c < cols; c++) {
            if (matrix[r][c] === 0) {
                matrix[r][0] = 0
                matrix[0][c] = 0
            }
        }
    }

    for (let r = 1; r < rows; r++) {
        for (let c = 1; c < cols; c++) {
            if (matrix[r][0] === 0 || matrix[0][c] === 0) matrix[r][c] = 0
        }
    }

    if (firstRowZero) for (let c = 0; c < cols; c++) matrix[0][c] = 0
    if (firstColZero) for (let r = 0; r < rows; r++) matrix[r][0] = 0
}

const m = [[1,1,1],[1,0,1],[1,1,1]]
setZeroes(m)
console.log(m) // [[1,0,1],[0,0,0],[1,0,1]]
