// Pattern: Tree Traversal (BFS)
// Problem: Binary Tree Level Order Traversal (LeetCode 102)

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

function levelOrder(root: TreeNode | null): number[][] {
    const result: number[][] = []
    if (!root) return result
    const queue: TreeNode[] = [root]
    while (queue.length) {
        const levelSize = queue.length
        const level: number[] = []
        for (let i = 0; i < levelSize; i++) {
            const node = queue.shift()!
            level.push(node.val)
            if (node.left) queue.push(node.left)
            if (node.right) queue.push(node.right)
        }
        result.push(level)
    }
    return result
}

// Time: O(n), Space: O(n)

const tree = new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)))
console.log(levelOrder(tree))
// [[3], [9, 20], [15, 7]]
console.log(levelOrder(null)) // []
