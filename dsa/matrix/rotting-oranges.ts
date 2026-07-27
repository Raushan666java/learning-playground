// Pattern: Multi-Source BFS
// Problem: Rotting Oranges (LeetCode 994)
// Time: O(m * n), Space: O(m * n)

function orangesRotting(grid: number[][]): number {
    const rows = grid.length, cols = grid[0].length
    const queue: [number, number][] = []
    let fresh = 0

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] === 2) queue.push([r, c])
            else if (grid[r][c] === 1) fresh++
        }
    }

    if (fresh === 0) return 0
    let minutes = 0
    const dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]

    while (queue.length && fresh) {
        const size = queue.length
        minutes++
        for (let i = 0; i < size; i++) {
            const [r, c] = queue.shift()!
            for (const [dr, dc] of dirs) {
                const nr = r + dr, nc = c + dc
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] === 1) {
                    grid[nr][nc] = 2
                    fresh--
                    queue.push([nr, nc])
                }
            }
        }
    }
    return fresh === 0 ? minutes : -1
}

console.log(orangesRotting([[2,1,1],[1,1,0],[0,1,1]])) // 4
console.log(orangesRotting([[2,1,1],[0,1,1],[1,0,1]])) // -1
