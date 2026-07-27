// Pattern: BST Inorder Swap Detection
// Problem: Recover Binary Search Tree (LeetCode 99)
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

function recoverTree(root: TreeNode | null): void {
    let first: TreeNode | null = null
    let second: TreeNode | null = null
    let prev: TreeNode | null = null

    function inorder(node: TreeNode | null): void {
        if (!node) return
        inorder(node.left)
        if (prev && prev.val > node.val) {
            if (!first) first = prev
            second = node
        }
        prev = node
        inorder(node.right)
    }

    inorder(root);
    [first!.val, second!.val] = [second!.val, first!.val]
}

function inorder(root: TreeNode | null): number[] {
    if (!root) return []
    return [...inorder(root.left), root.val, ...inorder(root.right)]
}

const bst = new TreeNode(1, new TreeNode(3, null, new TreeNode(2)))
console.log(inorder(bst)) // [3, 2, 1] — swapped
recoverTree(bst)
console.log(inorder(bst)) // [1, 2, 3]
