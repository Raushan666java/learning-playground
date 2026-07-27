// Pattern: BST Validation (Range Pass)
// Problem: Validate Binary Search Tree (LeetCode 98)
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

function isValidBST(root: TreeNode | null, min: number = -Infinity, max: number = Infinity): boolean {
    if (!root) return true
    if (root.val <= min || root.val >= max) return false
    return isValidBST(root.left, min, root.val) && isValidBST(root.right, root.val, max)
}

const valid = new TreeNode(2, new TreeNode(1), new TreeNode(3))
console.log(isValidBST(valid)) // true

const invalid = new TreeNode(5, new TreeNode(1), new TreeNode(4, new TreeNode(3), new TreeNode(6)))
console.log(isValidBST(invalid)) // false
