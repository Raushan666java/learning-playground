// Pattern: BST Search
// Problem: Search in a Binary Search Tree (LeetCode 700)
// Time: O(h), Space: O(h) recursive / O(1) iterative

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

function searchBST(root: TreeNode | null, val: number): TreeNode | null {
    if (!root || root.val === val) return root
    return val < root.val ? searchBST(root.left, val) : searchBST(root.right, val)
}

const bst = new TreeNode(4, new TreeNode(2, new TreeNode(1), new TreeNode(3)), new TreeNode(7))
console.log(searchBST(bst, 2)?.val) // 2
console.log(searchBST(bst, 5))      // null
