// Pattern: Max-Heap (Size K)
// Problem: K Closest Points to Origin (LeetCode 973)

function kClosest(points: number[][], k: number): number[][] {
    const heap: [number, number, number][] = [] // [dist, x, y]
    function push(item: [number, number, number]): void {
        heap.push(item)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p][0] >= heap[i][0]) break
            ;[heap[p], heap[i]] = [heap[i], heap[p]]
            i = p
        }
    }
    function pop(): void {
        heap[0] = heap[heap.length - 1]
        heap.pop()
        let i = 0
        const n = heap.length
        while (true) {
            let largest = i
            const l = 2 * i + 1
            const r = 2 * i + 2
            if (l < n && heap[l][0] > heap[largest][0]) largest = l
            if (r < n && heap[r][0] > heap[largest][0]) largest = r
            if (largest === i) break
            ;[heap[i], heap[largest]] = [heap[largest], heap[i]]
            i = largest
        }
    }
    for (const [x, y] of points) {
        const dist = x * x + y * y
        push([dist, x, y])
        if (heap.length > k) pop()
    }
    return heap.map(([, x, y]) => [x, y])
}

// Time: O(n log k), Space: O(k)

console.log(kClosest([[1, 3], [-2, 2]], 1)) // [[-2, 2]]
console.log(kClosest([[3, 3], [5, -1], [-2, 4]], 2)) // [[3, 3], [-2, 4]]
