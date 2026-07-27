// Pattern: Linked List (Iterative + Recursive)
// Problem: Reverse Linked List (LeetCode 206)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function reverseListIterative(head: ListNode | null): ListNode | null {
    let prev: ListNode | null = null
    let curr = head
    while (curr) {
        const next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    }
    return prev
}

function reverseListRecursive(head: ListNode | null): ListNode | null {
    if (!head || !head.next) return head
    const newHead = reverseListRecursive(head.next)
    head.next.next = head
    head.next = null
    return newHead
}

// Time: O(n), Space: O(1) iterative, O(n) recursive

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(reverseListIterative(list))

const list2 = new ListNode(1, new ListNode(2))
console.log(reverseListRecursive(list2))
