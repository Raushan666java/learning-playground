// Pattern: Min-Heap (Row Heads)
// Problem: Kth Smallest Element in a Sorted Matrix (LeetCode 378)

function kthSmallest(matrix: number[][], k: number): number {
    const n = matrix.length
    const heap: [number, number, number][] = [] // [value, row, col]
    function push(item: [number, number, number]): void {
        heap.push(item)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p][0] <= heap[i][0]) break
            ;[heap[p], heap[i]] = [heap[i], heap[p]]
            i = p
        }
    }
    function pop(): [number, number, number] {
        const top = heap[0]
        const last = heap.pop()!
        if (heap.length) {
            heap[0] = last
            let i = 0
            const len = heap.length
            while (true) {
                let s = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < len && heap[l][0] < heap[s][0]) s = l
                if (r < len && heap[r][0] < heap[s][0]) s = r
                if (s === i) break
                ;[heap[i], heap[s]] = [heap[s], heap[i]]
                i = s
            }
        }
        return top
    }
    for (let r = 0; r < Math.min(n, k); r++) {
        push([matrix[r][0], r, 0])
    }
    let result = 0
    for (let i = 0; i < k; i++) {
        const [val, r, c] = pop()
        result = val
        if (c + 1 < n) push([matrix[r][c + 1], r, c + 1])
    }
    return result
}

// Time: O(k log n), Space: O(n)

console.log(kthSmallest([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8)) // 13
console.log(kthSmallest([[1, 2], [3, 4]], 2)) // 2
console.log(kthSmallest([[-5]], 1)) // -5
