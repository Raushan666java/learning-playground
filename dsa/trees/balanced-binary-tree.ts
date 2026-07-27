// Pattern: Tree DFS (Height Check)
// Problem: Balanced Binary Tree (LeetCode 110)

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

function isBalanced(root: TreeNode | null): boolean {
    function height(node: TreeNode | null): number {
        if (!node) return 0
        const left = height(node.left)
        if (left === -1) return -1
        const right = height(node.right)
        if (right === -1) return -1
        if (Math.abs(left - right) > 1) return -1
        return 1 + Math.max(left, right)
    }
    return height(root) !== -1
}

// Time: O(n), Space: O(h)

const balanced = new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)))
console.log(isBalanced(balanced)) // true

const unbalanced = new TreeNode(1, new TreeNode(2, new TreeNode(3)), null)
console.log(isBalanced(unbalanced)) // false
