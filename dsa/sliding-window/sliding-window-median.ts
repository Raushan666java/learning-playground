// Pattern: Two Heaps (Max-Heap + Min-Heap) with Lazy Deletion
// Problem: Sliding Window Median (LeetCode 480)

import { BinaryHeap } from "../stacks-queues/binary-heap"

// Note: Using two MultiSets via binary heaps with lazy deletion
class DualHeap {
    private small: number[] = []   // max-heap (store negatives)
    private large: number[] = []   // min-heap
    private delayed = new Map<number, number>()
    private smallSize = 0
    private largeSize = 0

    private heapPush(heap: number[], val: number, isMax: boolean): void {
        heap.push(val)
        this.heapifyUp(heap, heap.length - 1, isMax)
    }

    private heapPop(heap: number[], isMax: boolean): number {
        if (heap.length === 0) throw new Error("heap empty")
        const top = heap[0]
        const last = heap.pop()!
        if (heap.length > 0) {
            heap[0] = last
            this.heapifyDown(heap, 0, isMax)
        }
        return top
    }

    private heapPeek(heap: number[]): number {
        return heap[0]
    }

    private heapifyUp(heap: number[], i: number, isMax: boolean): void {
        while (i > 0) {
            const parent = Math.floor((i - 1) / 2)
            if (isMax ? heap[i] > heap[parent] : heap[i] < heap[parent]) {
                const tmp = heap[i]; heap[i] = heap[parent]; heap[parent] = tmp
                i = parent
            } else break
        }
    }

    private heapifyDown(heap: number[], i: number, isMax: boolean): void {
        const n = heap.length
        while (true) {
            let smallest = i
            const left = 2 * i + 1
            const right = 2 * i + 2
            if (left < n && (isMax ? heap[left] > heap[smallest] : heap[left] < heap[smallest])) smallest = left
            if (right < n && (isMax ? heap[right] > heap[smallest] : heap[right] < heap[smallest])) smallest = right
            if (smallest !== i) {
                const tmp = heap[i]; heap[i] = heap[smallest]; heap[smallest] = tmp
                i = smallest
            } else break
        }
    }

    addNum(num: number): void {
        if (this.small.length === 0 || num <= -this.heapPeek(this.small)) {
            this.heapPush(this.small, -num, true)
            this.smallSize++
        } else {
            this.heapPush(this.large, num, false)
            this.largeSize++
        }
        this.balance()
    }

    private prune(heap: number[], isMax: boolean): void {
        while (heap.length > 0) {
            const val = isMax ? -this.heapPeek(heap) : this.heapPeek(heap)
            const delayedCount = this.delayed.get(val)
            if (delayedCount !== undefined && delayedCount > 0) {
                if (delayedCount === 1) this.delayed.delete(val)
                else this.delayed.set(val, delayedCount - 1)
                this.heapPop(heap, isMax)
            } else break
        }
    }

    private balance(): void {
        if (this.smallSize > this.largeSize + 1) {
            const val = -this.heapPop(this.small, true)
            this.smallSize--
            this.heapPush(this.large, val, false)
            this.largeSize++
            this.prune(this.small, true)
        } else if (this.largeSize > this.smallSize) {
            const val = this.heapPop(this.large, false)
            this.largeSize--
            this.heapPush(this.small, -val, true)
            this.smallSize++
            this.prune(this.large, false)
        }
        this.prune(this.small, true)
        this.prune(this.large, false)
    }

    removeNum(num: number): void {
        this.delayed.set(num, (this.delayed.get(num) ?? 0) + 1)
        if (num <= -this.heapPeek(this.small)) this.smallSize--
        else this.largeSize--
        this.balance()
    }

    findMedian(): number {
        if (this.smallSize > this.largeSize) return -this.heapPeek(this.small)
        return (-this.heapPeek(this.small) + this.heapPeek(this.large)) / 2
    }
}

function medianSlidingWindow(nums: number[], k: number): number[] {
    const result: number[] = []
    const dh = new DualHeap()

    for (let i = 0; i < k; i++) dh.addNum(nums[i])
    result.push(dh.findMedian())

    for (let i = k; i < nums.length; i++) {
        dh.addNum(nums[i])
        dh.removeNum(nums[i - k])
        result.push(dh.findMedian())
    }

    return result
}

// Time: O(n log k), Space: O(k)

console.log(medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))
// [1, -1, -1, 3, 5, 6]
console.log(medianSlidingWindow([1, 2, 3, 4, 2, 3, 1, 4, 2], 3))
// [2, 3, 3, 3, 2, 3, 2]
