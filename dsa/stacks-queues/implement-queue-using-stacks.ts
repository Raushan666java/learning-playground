// Pattern: Queue (Two Stacks)
// Problem: Implement Queue Using Stacks (LeetCode 232)

class MyQueue {
    private inStack: number[]
    private outStack: number[]

    constructor() {
        this.inStack = []
        this.outStack = []
    }

    push(x: number): void {
        this.inStack.push(x)
    }

    pop(): number {
        this.peek()
        return this.outStack.pop()!
    }

    peek(): number {
        if (this.outStack.length === 0) {
            while (this.inStack.length) {
                this.outStack.push(this.inStack.pop()!)
            }
        }
        return this.outStack[this.outStack.length - 1]
    }

    empty(): boolean {
        return this.inStack.length === 0 && this.outStack.length === 0
    }
}

// Time: O(1) amortized per operation, Space: O(n)

const q = new MyQueue()
q.push(1)
q.push(2)
console.log(q.peek()) // 1
console.log(q.pop())  // 1
console.log(q.empty())// false
