// Pattern: Intervals — Meeting Rooms II (min rooms)
// Problem: Meeting Rooms II (LeetCode 253)
// Time: O(n log n), Space: O(n)

function minMeetingRooms(intervals: number[][]): number {
    const starts = intervals.map(i => i[0]).sort((a, b) => a - b)
    const ends = intervals.map(i => i[1]).sort((a, b) => a - b)
    let rooms = 0, endIdx = 0
    for (let i = 0; i < starts.length; i++) {
        if (starts[i] < ends[endIdx]) {
            rooms++
        } else {
            endIdx++
        }
    }
    return rooms
}

console.log(minMeetingRooms([[0,30],[5,10],[15,20]])) // 2
