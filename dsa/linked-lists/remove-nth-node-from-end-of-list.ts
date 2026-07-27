// Pattern: Linked List (Two Pointers)
// Problem: Remove Nth Node From End of List (LeetCode 19)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function removeNthFromEnd(head: ListNode | null, n: number): ListNode | null {
    const dummy = new ListNode(0, head)
    let fast: ListNode | null = dummy
    let slow: ListNode | null = dummy
    for (let i = 0; i <= n; i++) {
        fast = fast!.next
    }
    while (fast) {
        slow = slow!.next
        fast = fast.next
    }
    slow!.next = slow!.next!.next
    return dummy.next
}

// Time: O(n), Space: O(1)

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(removeNthFromEnd(list, 2))

console.log(removeNthFromEnd(new ListNode(1), 1))
