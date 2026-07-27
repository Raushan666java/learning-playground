// Pattern: BST Trim (Range Pruning)
// Problem: Trim a Binary Search Tree (LeetCode 669)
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

function trimBST(root: TreeNode | null, low: number, high: number): TreeNode | null {
    if (!root) return null
    if (root.val < low) return trimBST(root.right, low, high)
    if (root.val > high) return trimBST(root.left, low, high)
    root.left = trimBST(root.left, low, high)
    root.right = trimBST(root.right, low, high)
    return root
}

function inorder(root: TreeNode | null): number[] {
    if (!root) return []
    return [...inorder(root.left), root.val, ...inorder(root.right)]
}

const bst = new TreeNode(3, new TreeNode(0, null, new TreeNode(2, new TreeNode(1), null)), new TreeNode(4))
console.log(inorder(trimBST(bst, 1, 3))) // [1, 2, 3]
