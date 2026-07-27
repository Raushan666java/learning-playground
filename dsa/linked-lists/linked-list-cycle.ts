// Pattern: Linked List (Fast & Slow Pointers)
// Problem: Linked List Cycle (LeetCode 141)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function hasCycle(head: ListNode | null): boolean {
    let slow = head
    let fast = head
    while (fast && fast.next) {
        slow = slow!.next
        fast = fast.next.next
        if (slow === fast) return true
    }
    return false
}

// Time: O(n), Space: O(1)

const cycleList = new ListNode(3)
const n2 = new ListNode(2)
const n0 = new ListNode(0)
const n4 = new ListNode(-4)
cycleList.next = n2
n2.next = n0
n0.next = n4
n4.next = n2
console.log(hasCycle(cycleList)) // true

const noCycle = new ListNode(1, new ListNode(2))
console.log(hasCycle(noCycle)) // false
