// Pattern: Linked List (Recursive Reverse Groups)
// Problem: Reverse Nodes in k-Group (LeetCode 25)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function reverseKGroup(head: ListNode | null, k: number): ListNode | null {
    let count = 0
    let curr = head
    while (curr && count < k) {
        curr = curr.next
        count++
    }
    if (count < k) return head
    let prev: ListNode | null = null
    let curr2: ListNode | null = head
    for (let i = 0; i < k; i++) {
        const next = curr2!.next
        curr2!.next = prev
        prev = curr2
        curr2 = next
    }
    head!.next = reverseKGroup(curr2, k)
    return prev
}

// Time: O(n), Space: O(n/k) recursion stack

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(reverseKGroup(list, 2))

const list2 = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
console.log(reverseKGroup(list2, 3))
