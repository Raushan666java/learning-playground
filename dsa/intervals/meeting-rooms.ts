// Pattern: Intervals — Meeting Rooms (can attend all?)
// Problem: Meeting Rooms (LeetCode 252)
// Time: O(n log n), Space: O(1)

function canAttendMeetings(intervals: number[][]): boolean {
    intervals.sort((a, b) => a[0] - b[0])
    for (let i = 1; i < intervals.length; i++) {
        if (intervals[i][0] < intervals[i - 1][1]) return false
    }
    return true
}

console.log(canAttendMeetings([[0,30],[5,10],[15,20]])) // false
console.log(canAttendMeetings([[7,10],[2,4]])) // true
