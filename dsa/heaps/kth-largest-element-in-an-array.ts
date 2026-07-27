// Pattern: Min-Heap (Size K) / Quickselect
// Problem: Kth Largest Element in an Array (LeetCode 215)

function findKthLargest(nums: number[], k: number): number {
    const heap: number[] = []
    function push(val: number): void {
        heap.push(val)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p] <= heap[i]) break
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
            let s = i
            const l = 2 * i + 1
            const r = 2 * i + 2
            if (l < n && heap[l] < heap[s]) s = l
            if (r < n && heap[r] < heap[s]) s = r
            if (s === i) break
            ;[heap[i], heap[s]] = [heap[s], heap[i]]
            i = s
        }
    }
    for (const n of nums) {
        push(n)
        if (heap.length > k) pop()
    }
    return heap[0]
}

// Time: O(n log k), Space: O(k)

console.log(findKthLargest([3, 2, 1, 5, 6, 4], 2)) // 5
console.log(findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)) // 4
