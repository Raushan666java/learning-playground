// Pattern: Dynamic Programming (Row Building)
// Problem: Pascal's Triangle (LeetCode 118)

function generate(numRows: number): number[][] {
    const triangle: number[][] = []
    for (let row = 0; row < numRows; row++) {
        const curr: number[] = new Array(row + 1).fill(1)
        for (let col = 1; col < row; col++) {
            curr[col] = triangle[row - 1][col - 1] + triangle[row - 1][col]
        }
        triangle.push(curr)
    }
    return triangle
}

// Time: O(n²), Space: O(n²)

console.log(generate(5))
// [[1], [1,1], [1,2,1], [1,3,3,1], [1,4,6,4,1]]
console.log(generate(1)) // [[1]]
