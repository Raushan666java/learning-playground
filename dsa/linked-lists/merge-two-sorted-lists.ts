// Pattern: Linked List (Two Pointers)
// Problem: Merge Two Sorted Lists (LeetCode 21)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function mergeTwoLists(list1: ListNode | null, list2: ListNode | null): ListNode | null {
    const dummy = new ListNode()
    let curr = dummy
    while (list1 && list2) {
        if (list1.val <= list2.val) {
            curr.next = list1
            list1 = list1.next
        } else {
            curr.next = list2
            list2 = list2.next
        }
        curr = curr.next
    }
    curr.next = list1 || list2
    return dummy.next
}

// Time: O(n + m), Space: O(1)

const a = new ListNode(1, new ListNode(2, new ListNode(4)))
const b = new ListNode(1, new ListNode(3, new ListNode(4)))
console.log(mergeTwoLists(a, b))

console.log(mergeTwoLists(null, new ListNode(0)))
