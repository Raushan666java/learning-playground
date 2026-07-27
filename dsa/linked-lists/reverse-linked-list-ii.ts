// Pattern: Linked List (Reverse Sublist)
// Problem: Reverse Linked List II (LeetCode 92)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function reverseBetween(head: ListNode | null, left: number, right: number): ListNode | null {
    const dummy = new ListNode(0, head)
    let prev: ListNode | null = dummy
    for (let i = 0; i < left - 1; i++) {
        prev = prev!.next
    }
    let curr = prev!.next
    for (let i = 0; i < right - left; i++) {
        const next = curr!.next
        curr!.next = next!.next
        next!.next = prev!.next
        prev!.next = next
    }
    return dummy.next
}

// Time: O(n), Space: O(1)

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(reverseBetween(list, 2, 4))

console.log(reverseBetween(new ListNode(5), 1, 1))
