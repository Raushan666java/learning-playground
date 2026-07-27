// Pattern: BST Construction (Mid as Root)
// Problem: Convert Sorted Array to BST (LeetCode 108)
// Time: O(n), Space: O(log n) recursion stack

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

function sortedArrayToBST(nums: number[]): TreeNode | null {
    if (!nums.length) return null
    const mid = Math.floor(nums.length / 2)
    const root = new TreeNode(nums[mid])
    root.left = sortedArrayToBST(nums.slice(0, mid))
    root.right = sortedArrayToBST(nums.slice(mid + 1))
    return root
}

function inorder(root: TreeNode | null): number[] {
    if (!root) return []
    return [...inorder(root.left), root.val, ...inorder(root.right)]
}

const bst = sortedArrayToBST([-10, -3, 0, 5, 9])
console.log(inorder(bst)) // [-10, -3, 0, 5, 9]
