// Pattern: Linked List (Find Mid + Reverse + Merge)
// Problem: Reorder List (LeetCode 143)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function reorderList(head: ListNode | null): void {
    if (!head) return
    let slow: ListNode | null = head
    let fast: ListNode | null = head
    while (fast && fast.next) {
        slow = slow!.next
        fast = fast.next.next
    }
    let prev: ListNode | null = null
    let curr: ListNode | null = slow
    while (curr) {
        const next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    }
    let first: ListNode | null = head
    let second: ListNode | null = prev
    while (second!.next) {
        const t1: ListNode | null = first!.next
        const t2: ListNode | null = second!.next
        first!.next = second
        second!.next = t1
        first = t1
        second = t2
    }
}

// Time: O(n), Space: O(1)

function printList(head: ListNode | null): number[] {
    const result: number[] = []
    let curr = head
    while (curr) { result.push(curr.val); curr = curr.next }
    return result
}

const list = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4))))
reorderList(list)
console.log(printList(list)) // [1, 4, 2, 3]

const list2 = new ListNode(1, new ListNode(2, new ListNode(3, new ListNode(4, new ListNode(5)))))
reorderList(list2)
console.log(printList(list2)) // [1, 5, 2, 4, 3]
