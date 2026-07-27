// Pattern: Greedy — Queue Reconstruction by Height
// Problem: Queue Reconstruction by Height (LeetCode 406)
// Time: O(n^2), Space: O(n)

function reconstructQueue(people: number[][]): number[][] {
    people.sort((a, b) => b[0] - a[0] || a[1] - b[1])
    const result: number[][] = []
    for (const p of people) {
        result.splice(p[1], 0, p)
    }
    return result
}

console.log(reconstructQueue([[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]]))
// [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]]
