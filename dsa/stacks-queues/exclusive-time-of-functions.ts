// Pattern: Stack (Interval Tracking)
// Problem: Exclusive Time of Functions (LeetCode 636)

function exclusiveTime(n: number, logs: string[]): number[] {
    const result = new Array(n).fill(0)
    const stack: number[] = []
    let prevTime = 0
    for (const log of logs) {
        const parts = log.split(':')
        const id = parseInt(parts[0])
        const type = parts[1]
        const time = parseInt(parts[2])
        if (type === 'start') {
            if (stack.length) {
                result[stack[stack.length - 1]] += time - prevTime
            }
            stack.push(id)
            prevTime = time
        } else {
            stack.pop()
            result[id] += time - prevTime + 1
            prevTime = time + 1
        }
    }
    return result
}

// Time: O(n), Space: O(n)

console.log(exclusiveTime(2, [
    "0:start:0", "1:start:2", "1:end:5", "0:end:6"
])) // [3, 4]

console.log(exclusiveTime(1, [
    "0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7"
])) // [8]
