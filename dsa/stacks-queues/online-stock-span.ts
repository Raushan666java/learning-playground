// Pattern: Monotonic Stack
// Problem: Online Stock Span (LeetCode 901)

class StockSpanner {
    private stack: [number, number][]

    constructor() {
        this.stack = []
    }

    next(price: number): number {
        let span = 1
        while (this.stack.length && this.stack[this.stack.length - 1][0] <= price) {
            span += this.stack.pop()![1]
        }
        this.stack.push([price, span])
        return span
    }
}

// Time: O(1) amortized, Space: O(n)

const sp = new StockSpanner()
console.log(sp.next(100)) // 1
console.log(sp.next(80))  // 1
console.log(sp.next(60))  // 1
console.log(sp.next(70))  // 2
console.log(sp.next(60))  // 1
console.log(sp.next(75))  // 4
console.log(sp.next(85))  // 6
