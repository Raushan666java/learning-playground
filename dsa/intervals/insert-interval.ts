// Pattern: Intervals — Insert interval
// Problem: Insert Interval (LeetCode 57)
// Time: O(n), Space: O(n)

function insert(intervals: number[][], newInterval: number[]): number[][] {
    const result: number[][] = []
    let [start, end] = newInterval
    let i = 0
    while (i < intervals.length && intervals[i][1] < start) {
        result.push(intervals[i])
        i++
    }
    while (i < intervals.length && intervals[i][0] <= end) {
        start = Math.min(start, intervals[i][0])
        end = Math.max(end, intervals[i][1])
        i++
    }
    result.push([start, end])
    while (i < intervals.length) {
        result.push(intervals[i])
        i++
    }
    return result
}

console.log(insert([[1,3],[6,9]], [2,5])) // [[1,5],[6,9]]
