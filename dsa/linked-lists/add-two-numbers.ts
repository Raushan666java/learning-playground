// Pattern: Linked List (Math)
// Problem: Add Two Numbers (LeetCode 2)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function addTwoNumbers(l1: ListNode | null, l2: ListNode | null): ListNode | null {
    const dummy = new ListNode()
    let curr = dummy
    let carry = 0
    while (l1 || l2 || carry) {
        const sum = (l1?.val ?? 0) + (l2?.val ?? 0) + carry
        carry = Math.floor(sum / 10)
        curr.next = new ListNode(sum % 10)
        curr = curr.next
        if (l1) l1 = l1.next
        if (l2) l2 = l2.next
    }
    return dummy.next
}

// Time: O(max(n, m)), Space: O(max(n, m))

const l1 = new ListNode(2, new ListNode(4, new ListNode(3)))
const l2 = new ListNode(5, new ListNode(6, new ListNode(4)))
console.log(addTwoNumbers(l1, l2)) // 7 -> 0 -> 8

const l3 = new ListNode(9, new ListNode(9, new ListNode(9)))
const l4 = new ListNode(1)
console.log(addTwoNumbers(l3, l4)) // 0 -> 0 -> 0 -> 1
