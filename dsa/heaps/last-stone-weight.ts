// Pattern: Max-Heap
// Problem: Last Stone Weight (LeetCode 1046)

class MaxHeap {
    private data: number[] = []
    push(val: number): void {
        this.data.push(val)
        let i = this.data.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (this.data[p] >= this.data[i]) break
            ;[this.data[p], this.data[i]] = [this.data[i], this.data[p]]
            i = p
        }
    }
    pop(): number {
        const top = this.data[0]
        const last = this.data.pop()!
        if (this.data.length) {
            this.data[0] = last
            let i = 0
            const n = this.data.length
            while (true) {
                let largest = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < n && this.data[l] > this.data[largest]) largest = l
                if (r < n && this.data[r] > this.data[largest]) largest = r
                if (largest === i) break
                ;[this.data[i], this.data[largest]] = [this.data[largest], this.data[i]]
                i = largest
            }
        }
        return top
    }
    size(): number { return this.data.length }
}

function lastStoneWeight(stones: number[]): number {
    const heap = new MaxHeap()
    for (const s of stones) heap.push(s)
    while (heap.size() > 1) {
        const y = heap.pop()
        const x = heap.pop()
        if (y !== x) heap.push(y - x)
    }
    return heap.size() === 0 ? 0 : heap.pop()
}

// Time: O(n log n), Space: O(n)

console.log(lastStoneWeight([2, 7, 4, 1, 8, 1])) // 1
console.log(lastStoneWeight([1]))                // 1
console.log(lastStoneWeight([3, 3]))             // 0
