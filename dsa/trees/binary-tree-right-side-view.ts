// Pattern: Tree BFS (Level Order)
// Problem: Binary Tree Right Side View (LeetCode 199)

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

function rightSideView(root: TreeNode | null): number[] {
    const result: number[] = []
    if (!root) return result
    const queue: TreeNode[] = [root]
    while (queue.length) {
        const levelSize = queue.length
        for (let i = 0; i < levelSize; i++) {
            const node = queue.shift()!
            if (i === levelSize - 1) result.push(node.val)
            if (node.left) queue.push(node.left)
            if (node.right) queue.push(node.right)
        }
    }
    return result
}

// Time: O(n), Space: O(n)

const tree = new TreeNode(1, new TreeNode(2, null, new TreeNode(5)), new TreeNode(3, null, new TreeNode(4)))
console.log(rightSideView(tree)) // [1, 3, 4]
console.log(rightSideView(null)) // []
