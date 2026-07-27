// Pattern: Intervals — Min arrows to burst balloons
// Problem: Minimum Number of Arrows to Burst Balloons (LeetCode 452)
// Time: O(n log n), Space: O(1)

function findMinArrowShots(points: number[][]): number {
    points.sort((a, b) => a[1] - b[1])
    let arrows = 1
    let end = points[0][1]
    for (let i = 1; i < points.length; i++) {
        if (points[i][0] > end) {
            arrows++
            end = points[i][1]
        }
    }
    return arrows
}

console.log(findMinArrowShots([[10,16],[2,8],[1,6],[7,12]])) // 2
