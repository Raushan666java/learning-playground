// Pattern: BFS from Multi-Source (All Zeros)
// Problem: 01 Matrix (LeetCode 542)
// Time: O(m * n), Space: O(m * n)

function updateMatrix(mat: number[][]): number[][] {
    const rows = mat.length, cols = mat[0].length
    const dist: number[][] = Array.from({ length: rows }, () => Array(cols).fill(Infinity))
    const queue: [number, number][] = []

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (mat[r][c] === 0) {
                dist[r][c] = 0
                queue.push([r, c])
            }
        }
    }

    const dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    while (queue.length) {
        const [r, c] = queue.shift()!
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && dist[nr][nc] > dist[r][c] + 1) {
                dist[nr][nc] = dist[r][c] + 1
                queue.push([nr, nc])
            }
        }
    }
    return dist
}

console.log(updateMatrix([[0,0,0],[0,1,0],[0,0,0]]))
// [[0,0,0],[0,1,0],[0,0,0]]
console.log(updateMatrix([[0,0,0],[0,1,0],[1,1,1]]))
// [[0,0,0],[0,1,0],[1,2,1]]
