// Pattern: Two Heaps (Max-Heap + Min-Heap)
// Problem: Find Median from Data Stream (LeetCode 295)

class MedianFinder {
    private left: number[]  // max-heap
    private right: number[] // min-heap

    constructor() {
        this.left = []
        this.right = []
    }

    private pushMax(heap: number[], val: number): void {
        heap.push(val)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p] >= heap[i]) break
            ;[heap[p], heap[i]] = [heap[i], heap[p]]
            i = p
        }
    }

    private popMax(heap: number[]): number {
        const top = heap[0]
        const last = heap.pop()!
        if (heap.length) {
            heap[0] = last
            let i = 0
            const n = heap.length
            while (true) {
                let largest = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < n && heap[l] > heap[largest]) largest = l
                if (r < n && heap[r] > heap[largest]) largest = r
                if (largest === i) break
                ;[heap[i], heap[largest]] = [heap[largest], heap[i]]
                i = largest
            }
        }
        return top
    }

    private pushMin(heap: number[], val: number): void {
        heap.push(val)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p] <= heap[i]) break
            ;[heap[p], heap[i]] = [heap[i], heap[p]]
            i = p
        }
    }

    private popMin(heap: number[]): number {
        const top = heap[0]
        const last = heap.pop()!
        if (heap.length) {
            heap[0] = last
            let i = 0
            const n = heap.length
            while (true) {
                let smallest = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < n && heap[l] < heap[smallest]) smallest = l
                if (r < n && heap[r] < heap[smallest]) smallest = r
                if (smallest === i) break
                ;[heap[i], heap[smallest]] = [heap[smallest], heap[i]]
                i = smallest
            }
        }
        return top
    }

    addNum(num: number): void {
        if (this.left.length === 0 || num <= this.left[0]) {
            this.pushMax(this.left, num)
        } else {
            this.pushMin(this.right, num)
        }
        if (this.left.length > this.right.length + 1) {
            this.pushMin(this.right, this.popMax(this.left))
        } else if (this.right.length > this.left.length) {
            this.pushMax(this.left, this.popMin(this.right))
        }
    }

    findMedian(): number {
        if (this.left.length > this.right.length) {
            return this.left[0]
        }
        return (this.left[0] + this.right[0]) / 2
    }
}

// Time: O(log n) add, O(1) find, Space: O(n)

const mf = new MedianFinder()
mf.addNum(1)
mf.addNum(2)
console.log(mf.findMedian()) // 1.5
mf.addNum(3)
console.log(mf.findMedian()) // 2
