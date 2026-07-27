// Pattern: Graphs — DFS from boundary
// Problem: Pacific Atlantic Water Flow (LeetCode 417)
// Time: O(m*n), Space: O(m*n)

function pacificAtlantic(heights: number[][]): number[][] {
    const rows = heights.length, cols = heights[0].length
    const pac = Array.from({ length: rows }, () => new Array(cols).fill(false))
    const atl = Array.from({ length: rows }, () => new Array(cols).fill(false))

    for (let r = 0; r < rows; r++) {
        dfs(heights, pac, r, 0)
        dfs(heights, atl, r, cols - 1)
    }
    for (let c = 0; c < cols; c++) {
        dfs(heights, pac, 0, c)
        dfs(heights, atl, rows - 1, c)
    }

    const result: number[][] = []
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (pac[r][c] && atl[r][c]) result.push([r, c])
        }
    }
    return result
}

function dfs(heights: number[][], visited: boolean[][], r: number, c: number): void {
    visited[r][c] = true
    const dirs = [[-1,0],[1,0],[0,-1],[0,1]]
    for (const [dr, dc] of dirs) {
        const nr = r + dr, nc = c + dc
        if (nr >= 0 && nr < heights.length && nc >= 0 && nc < heights[0].length
            && !visited[nr][nc] && heights[nr][nc] >= heights[r][c]) {
            dfs(heights, visited, nr, nc)
        }
    }
}

console.log(pacificAtlantic([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]))
// [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
