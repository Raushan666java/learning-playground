// Pattern: BST Inorder Traversal
// Problem: Kth Smallest Element in a BST (LeetCode 230)
// Time: O(n), Space: O(h)

class TreeNode {
    val: number
    left: TreeNode | null
    right: TreeNode | null
    constructor(val?: number, left?: TreeNode | null, right?: TreeNode | null) {
        this.val = val === undefined ? 0 : val
        this.left = left === undefined ? null : left
        this.right = right === undefined ? null : right
    }
}

function kthSmallest(root: TreeNode | null, k: number): number {
    const stack: TreeNode[] = []
    let curr = root
    while (curr || stack.length) {
        while (curr) {
            stack.push(curr)
            curr = curr.left
        }
        curr = stack.pop()!
        if (--k === 0) return curr.val
        curr = curr.right
    }
    return -1
}

const bst = new TreeNode(3, new TreeNode(1, null, new TreeNode(2)), new TreeNode(4))
console.log(kthSmallest(bst, 1)) // 1
console.log(kthSmallest(bst, 2)) // 2
console.log(kthSmallest(bst, 3)) // 3
