// Pattern: Linked List (Two Pointers)
// Problem: Intersection of Two Linked Lists (LeetCode 160)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function getIntersectionNode(headA: ListNode | null, headB: ListNode | null): ListNode | null {
    let a: ListNode | null = headA
    let b: ListNode | null = headB
    while (a !== b) {
        a = a ? a.next : headB
        b = b ? b.next : headA
    }
    return a
}

// Time: O(n + m), Space: O(1)

const common = new ListNode(8, new ListNode(4, new ListNode(5)))
const listA = new ListNode(4, new ListNode(1))
listA.next = common
const listB = new ListNode(5, new ListNode(6, new ListNode(1)))
listB.next = common
console.log(getIntersectionNode(listA, listB)?.val) // 8

const disA = new ListNode(2, new ListNode(6, new ListNode(4)))
const disB = new ListNode(1, new ListNode(5))
console.log(getIntersectionNode(disA, disB)) // null
