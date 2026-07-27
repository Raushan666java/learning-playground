// Pattern: Intervals — Merge overlapping intervals
// Problem: Merge Intervals (LeetCode 56)
// Time: O(n log n), Space: O(n)

function merge(intervals: number[][]): number[][] {
    intervals.sort((a, b) => a[0] - b[0])
    const result: number[][] = [intervals[0]]
    for (let i = 1; i < intervals.length; i++) {
        const last = result[result.length - 1]
        if (intervals[i][0] <= last[1]) {
            last[1] = Math.max(last[1], intervals[i][1])
        } else {
            result.push(intervals[i])
        }
    }
    return result
}

console.log(merge([[1,3],[2,6],[8,10],[15,18]])) // [[1,6],[8,10],[15,18]]
