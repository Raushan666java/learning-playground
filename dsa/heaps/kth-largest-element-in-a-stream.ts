// Pattern: Min-Heap (Size K)
// Problem: Kth Largest Element in a Stream (LeetCode 703)

class KthLargest {
    private heap: number[]
    private k: number

    constructor(k: number, nums: number[]) {
        this.k = k
        this.heap = []
        for (const n of nums) this.add(n)
    }

    add(val: number): number {
        this.heap.push(val)
        let i = this.heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (this.heap[p] <= this.heap[i]) break
            ;[this.heap[p], this.heap[i]] = [this.heap[i], this.heap[p]]
            i = p
        }
        if (this.heap.length > this.k) {
            this.heap[0] = this.heap[this.heap.length - 1]
            this.heap.pop()
            let i = 0
            const n = this.heap.length
            while (true) {
                let smallest = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < n && this.heap[l] < this.heap[smallest]) smallest = l
                if (r < n && this.heap[r] < this.heap[smallest]) smallest = r
                if (smallest === i) break
                ;[this.heap[i], this.heap[smallest]] = [this.heap[smallest], this.heap[i]]
                i = smallest
            }
        }
        return this.heap[0]
    }
}

// Time: O(log k) per add, Space: O(k)

const kth = new KthLargest(3, [4, 5, 8, 2])
console.log(kth.add(3))  // 4
console.log(kth.add(5))  // 5
console.log(kth.add(10)) // 5
console.log(kth.add(9))  // 8
console.log(kth.add(4))  // 8
