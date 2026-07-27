// Pattern: Boundary Traversal
// Problem: Spiral Matrix (LeetCode 54)
// Time: O(m * n), Space: O(1) excluding output

function spiralOrder(matrix: number[][]): number[] {
    const result: number[] = []
    let top = 0, bottom = matrix.length - 1
    let left = 0, right = matrix[0].length - 1

    while (top <= bottom && left <= right) {
        for (let c = left; c <= right; c++) result.push(matrix[top][c])
        top++
        for (let r = top; r <= bottom; r++) result.push(matrix[r][right])
        right--
        if (top <= bottom) {
            for (let c = right; c >= left; c--) result.push(matrix[bottom][c])
            bottom--
        }
        if (left <= right) {
            for (let r = bottom; r >= top; r--) result.push(matrix[r][left])
            left++
        }
    }
    return result
}

console.log(spiralOrder([[1,2,3],[4,5,6],[7,8,9]])) // [1,2,3,6,9,8,7,4,5]
console.log(spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]])) // [1,2,3,4,8,12,11,10,9,5,6,7]
