// Pattern: Max-Heap + Queue (Cool-down)
// Problem: Task Scheduler (LeetCode 621)

function leastInterval(tasks: string[], n: number): number {
    const freq = new Map<string, number>()
    for (const t of tasks) freq.set(t, (freq.get(t) ?? 0) + 1)
    const maxHeap: number[] = []
    function push(v: number): void {
        maxHeap.push(v)
        let i = maxHeap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (maxHeap[p] >= maxHeap[i]) break
            ;[maxHeap[p], maxHeap[i]] = [maxHeap[i], maxHeap[p]]
            i = p
        }
    }
    function pop(): number {
        const top = maxHeap[0]
        const last = maxHeap.pop()!
        if (maxHeap.length) {
            maxHeap[0] = last
            let i = 0
            const len = maxHeap.length
            while (true) {
                let largest = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < len && maxHeap[l] > maxHeap[largest]) largest = l
                if (r < len && maxHeap[r] > maxHeap[largest]) largest = r
                if (largest === i) break
                ;[maxHeap[i], maxHeap[largest]] = [maxHeap[largest], maxHeap[i]]
                i = largest
            }
        }
        return top
    }
    for (const count of freq.values()) push(count)
    let time = 0
    const queue: [number, number][] = [] // [remainingCount, availableAt]
    while (maxHeap.length || queue.length) {
        time++
        if (maxHeap.length) {
            let count = pop() - 1
            if (count > 0) queue.push([count, time + n])
        }
        if (queue.length && queue[0][1] === time) {
            push(queue.shift()![0])
        }
    }
    return time
}

// Time: O(m log k) where m = total tasks, k = distinct tasks
// Space: O(k)

console.log(leastInterval(["A", "A", "A", "B", "B", "B"], 2)) // 8
console.log(leastInterval(["A", "A", "A", "B", "B", "B"], 0)) // 6
console.log(leastInterval(["A", "A", "A", "A", "A", "A", "B", "C", "D", "E", "F", "G"], 2)) // 16
