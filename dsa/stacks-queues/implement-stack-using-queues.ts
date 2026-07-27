// Pattern: Stack (Single Queue)
// Problem: Implement Stack Using Queues (LeetCode 225)

class MyStack {
    private queue: number[]

    constructor() {
        this.queue = []
    }

    push(x: number): void {
        this.queue.push(x)
        for (let i = 0; i < this.queue.length - 1; i++) {
            this.queue.push(this.queue.shift()!)
        }
    }

    pop(): number {
        return this.queue.shift()!
    }

    top(): number {
        return this.queue[0]
    }

    empty(): boolean {
        return this.queue.length === 0
    }
}

// Time: O(n) push, O(1) pop/peek, Space: O(n)

const s = new MyStack()
s.push(1)
s.push(2)
console.log(s.top())  // 2
console.log(s.pop())  // 2
console.log(s.empty())// false
