// Pattern: Linked List (Fast & Slow Pointers)
// Problem: Middle of the Linked List (LeetCode 876)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function middleNode(head: ListNode | null): ListNode | null {
    let slow = head
    let fast = head
    while (fast && fast.next) {
        slow = slow!.next
        fast = fast.next.next
    }
    return slow
}

// Time: O(n), Space: O(1)

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(middleNode(list)?.val) // 3

const list2 = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5, new ListNode(6))))))
console.log(middleNode(list2)?.val) // 4
