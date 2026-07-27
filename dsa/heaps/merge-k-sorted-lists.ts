// Pattern: Min-Heap (Priority Queue)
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
    const heap: ListNode[] = []
    function push(node: ListNode): void {
        heap.push(node)
        let i = heap.length - 1
        while (i > 0) {
            const p = (i - 1) >> 1
            if (heap[p].val <= heap[i].val) break
            ;[heap[p], heap[i]] = [heap[i], heap[p]]
            i = p
        }
    }
    function pop(): ListNode {
        const top = heap[0]
        const last = heap.pop()!
        if (heap.length) {
            heap[0] = last
            let i = 0
            const n = heap.length
            while (true) {
                let s = i
                const l = 2 * i + 1
                const r = 2 * i + 2
                if (l < n && heap[l].val < heap[s].val) s = l
                if (r < n && heap[r].val < heap[s].val) s = r
                if (s === i) break
                ;[heap[i], heap[s]] = [heap[s], heap[i]]
                i = s
            }
        }
        return top
    }
    for (const list of lists) {
        if (list) push(list)
    }
    const dummy = new ListNode()
    let curr = dummy
    while (heap.length) {
        const node = pop()
        curr.next = node
        curr = curr.next
        if (node.next) push(node.next)
    }
    return dummy.next
}

// Time: O(n log k), Space: O(k)

const lists = [
    new ListNode(1, new ListNode(4, new ListNode(5))),
    new ListNode(1, new ListNode(3, new ListNode(4))),
    new ListNode(2, new ListNode(6)),
]
console.log(mergeKLists(lists))
console.log(mergeKLists([]))
