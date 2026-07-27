// Pattern: Graphs — DFS
// Problem: Flood Fill (LeetCode 733)
// Time: O(m*n), Space: O(m*n)

function floodFill(image: number[][], sr: number, sc: number, color: number): number[][] {
    const original = image[sr][sc]
    if (original === color) return image
    fill(image, sr, sc, original, color)
    return image
}

function fill(image: number[][], r: number, c: number, original: number, color: number): void {
    if (r < 0 || r >= image.length || c < 0 || c >= image[0].length || image[r][c] !== original) return
    image[r][c] = color
    fill(image, r - 1, c, original, color)
    fill(image, r + 1, c, original, color)
    fill(image, r, c - 1, original, color)
    fill(image, r, c + 1, original, color)
}

console.log(floodFill([[1,1,1],[1,1,0],[1,0,1]], 1, 1, 2))
// [[2,2,2],[2,2,0],[2,0,1]]
