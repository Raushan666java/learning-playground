// Pattern: BST Insert
// Problem: Insert into a Binary Search Tree (LeetCode 701)
// Time: O(h), Space: O(h)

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

function insertIntoBST(root: TreeNode | null, val: number): TreeNode | null {
    if (!root) return new TreeNode(val)
    if (val < root.val) root.left = insertIntoBST(root.left, val)
    else root.right = insertIntoBST(root.right, val)
    return root
}

function inorder(root: TreeNode | null): number[] {
    if (!root) return []
    return [...inorder(root.left), root.val, ...inorder(root.right)]
}

const bst = insertIntoBST(null, 4)
insertIntoBST(bst, 2)
insertIntoBST(bst, 7)
insertIntoBST(bst, 1)
insertIntoBST(bst, 3)
console.log(inorder(bst)) // [1, 2, 3, 4, 7]
