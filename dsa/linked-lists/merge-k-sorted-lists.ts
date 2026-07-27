// Pattern: Linked List (Divide & Conquer / Heap)
// Problem: Merge k Sorted Lists (LeetCode 23)

class ListNode {
    val: number
    next: ListNode | null
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
    }
}

function mergeKLists(lists: Array<ListNode | null>): ListNode | null {
    if (lists.length === 0) return null
    let interval = 1
    while (interval < lists.length) {
        for (let i = 0; i + interval < lists.length; i += interval * 2) {
            lists[i] = mergeTwo(lists[i], lists[i + interval])
        }
        interval *= 2
    }
    return lists[0]
}

function mergeTwo(l1: ListNode | null, l2: ListNode | null): ListNode | null {
    const dummy = new ListNode()
    let curr = dummy
    while (l1 && l2) {
        if (l1.val <= l2.val) { curr.next = l1; l1 = l1.next }
        else { curr.next = l2; l2 = l2.next }
        curr = curr.next
    }
    curr.next = l1 || l2
    return dummy.next
}

// Time: O(n log k), Space: O(1) where k = number of lists

const lists = [
    new ListNode(1, new ListNode(4, new ListNode(5))),
    new ListNode(1, new ListNode(3, new ListNode(4))),
    new ListNode(2, new ListNode(6)),
]
console.log(mergeKLists(lists))

console.log(mergeKLists([]))
