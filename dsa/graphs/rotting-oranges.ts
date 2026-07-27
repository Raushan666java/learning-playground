// Pattern: Graphs — Multi-source BFS
// Problem: Rotting Oranges (LeetCode 994)
// Time: O(m*n), Space: O(m*n)

function orangesRotting(grid: number[][]): number {
    const q: [number, number][] = []
    let fresh = 0
    for (let r = 0; r < grid.length; r++) {
        for (let c = 0; c < grid[0].length; c++) {
            if (grid[r][c] === 2) q.push([r, c])
            else if (grid[r][c] === 1) fresh++
        }
    }
    if (fresh === 0) return 0
    const dirs = [[-1,0],[1,0],[0,-1],[0,1]]
    let minutes = -1
    let head = 0
    while (head < q.length) {
        const size = q.length
        while (head < size) {
            const [r, c] = q[head++]
            for (const [dr, dc] of dirs) {
                const nr = r + dr, nc = c + dc
                if (nr >= 0 && nr < grid.length && nc >= 0 && nc < grid[0].length && grid[nr][nc] === 1) {
                    grid[nr][nc] = 2
                    fresh--
                    q.push([nr, nc])
                }
            }
        }
        minutes++
    }
    return fresh === 0 ? minutes : -1
}

console.log(orangesRotting([[2,1,1],[1,1,0],[0,1,1]])) // 4
