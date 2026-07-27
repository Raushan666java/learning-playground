// Pattern: Stack (Two Stacks)
// Problem: Min Stack (LeetCode 155)

class MinStack {
    private stack: number[]
    private minStack: number[]

    constructor() {
        this.stack = []
        this.minStack = []
    }

    push(val: number): void {
        this.stack.push(val)
        if (this.minStack.length === 0 || val <= this.minStack[this.minStack.length - 1]) {
            this.minStack.push(val)
        }
    }

    pop(): void {
        if (this.stack.pop() === this.minStack[this.minStack.length - 1]) {
            this.minStack.pop()
        }
    }

    top(): number {
        return this.stack[this.stack.length - 1]
    }

    getMin(): number {
        return this.minStack[this.minStack.length - 1]
    }
}

// Time: O(1) each, Space: O(n)

const ms = new MinStack()
ms.push(-2)
ms.push(0)
ms.push(-3)
console.log(ms.getMin()) // -3
ms.pop()
console.log(ms.top())    // 0
console.log(ms.getMin()) // -2
