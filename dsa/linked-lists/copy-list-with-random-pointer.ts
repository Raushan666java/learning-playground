// Pattern: Linked List (Hash Map / Interleave)
// Problem: Copy List with Random Pointer (LeetCode 138)

class Node {
    val: number
    next: Node | null
    random: Node | null
    constructor(val?: number, next?: Node | null, random?: Node | null) {
        this.val = val === undefined ? 0 : val
        this.next = next === undefined ? null : next
        this.random = random === undefined ? null : random
    }
}

function copyRandomList(head: Node | null): Node | null {
    if (!head) return null
    let curr: Node | null = head
    while (curr) {
        const copy = new Node(curr.val, curr.next, null)
        curr.next = copy
        curr = copy.next
    }
    curr = head
    while (curr) {
        if (curr.random) {
            curr.next!.random = curr.random.next
        }
        curr = curr.next!.next
    }
    curr = head
    const newHead = head.next
    while (curr) {
        const copy: Node = curr.next as Node
        curr.next = copy.next
        curr = curr.next
        if (curr) copy.next = curr.next
    }
    return newHead
}

// Time: O(n), Space: O(1)

const n1 = new Node(7)
const n2 = new Node(13)
const n3 = new Node(11)
const n4 = new Node(10)
const n5 = new Node(1)
n1.next = n2; n2.next = n3; n3.next = n4; n4.next = n5
n2.random = n1; n3.random = n5; n4.random = n3; n5.random = n1
const copy = copyRandomList(n1)
console.log(copy?.val, copy?.next?.val, copy?.next?.random?.val)
