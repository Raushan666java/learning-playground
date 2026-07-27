// Pattern: Tree DFS (Depth Calculation)
// Problem: Diameter of Binary Tree (LeetCode 543)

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

function diameterOfBinaryTree(root: TreeNode | null): number {
    let diameter = 0
    function depth(node: TreeNode | null): number {
        if (!node) return 0
        const left = depth(node.left)
        const right = depth(node.right)
        diameter = Math.max(diameter, left + right)
        return 1 + Math.max(left, right)
    }
    depth(root)
    return diameter
}

// Time: O(n), Space: O(h)

const tree = new TreeNode(1, new TreeNode(2, new TreeNode(4), new TreeNode(5)), new TreeNode(3))
console.log(diameterOfBinaryTree(tree)) // 3

const tree2 = new TreeNode(1, new TreeNode(2), null)
console.log(diameterOfBinaryTree(tree2)) // 1
