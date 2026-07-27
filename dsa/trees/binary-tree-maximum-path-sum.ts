// Pattern: Tree DFS (Maximum Path)
// Problem: Binary Tree Maximum Path Sum (LeetCode 124)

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

function maxPathSum(root: TreeNode | null): number {
    let maxSum = -Infinity
    function gain(node: TreeNode | null): number {
        if (!node) return 0
        const left = Math.max(gain(node.left), 0)
        const right = Math.max(gain(node.right), 0)
        maxSum = Math.max(maxSum, node.val + left + right)
        return node.val + Math.max(left, right)
    }
    gain(root)
    return maxSum
}

// Time: O(n), Space: O(h)

const tree = new TreeNode(1, new TreeNode(2), new TreeNode(3))
console.log(maxPathSum(tree)) // 6

const tree2 = new TreeNode(-10,
    new TreeNode(9),
    new TreeNode(20, new TreeNode(15), new TreeNode(7))
)
console.log(maxPathSum(tree2)) // 42
