// Pattern: Tree DFS (Recursion)
// Problem: Maximum Depth of Binary Tree (LeetCode 104)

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

function maxDepth(root: TreeNode | null): number {
    if (!root) return 0
    return 1 + Math.max(maxDepth(root.left), maxDepth(root.right))
}

// Time: O(n), Space: O(h) where h = height

const tree = new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)))
console.log(maxDepth(tree)) // 3
console.log(maxDepth(null)) // 0
