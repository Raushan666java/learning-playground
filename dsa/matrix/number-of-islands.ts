// Pattern: Matrix DFS (Sink Islands)
// Problem: Number of Islands (LeetCode 200)
// Time: O(m * n), Space: O(m * n)

function numIslands(grid: string[][]): number {
    let count = 0
    for (let r = 0; r < grid.length; r++) {
        for (let c = 0; c < grid[0].length; c++) {
            if (grid[r][c] === '1') {
                count++
                dfs(grid, r, c)
            }
        }
    }
    return count
}

function dfs(grid: string[][], r: number, c: number): void {
    if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length || grid[r][c] !== '1') return
    grid[r][c] = '0'
    dfs(grid, r - 1, c)
    dfs(grid, r + 1, c)
    dfs(grid, r, c - 1)
    dfs(grid, r, c + 1)
}

console.log(numIslands([
    ['1','1','1','1','0'],
    ['1','1','0','1','0'],
    ['1','1','0','0','0'],
    ['0','0','0','0','0']
])) // 1

console.log(numIslands([
    ['1','1','0','0','0'],
    ['1','1','0','0','0'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1']
])) // 3
