// Pattern: Tree Traversal (DFS)
// Problem: Binary Tree Preorder Traversal (LeetCode 144)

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

function preorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = []
    const stack: (TreeNode | null)[] = [root]
    while (stack.length) {
        const node = stack.pop()
        if (node) {
            result.push(node.val)
            stack.push(node.right)
            stack.push(node.left)
        }
    }
    return result
}

// Time: O(n), Space: O(n)

const tree = new TreeNode(1, null, new TreeNode(2, new TreeNode(3)))
console.log(preorderTraversal(tree)) // [1, 2, 3]
console.log(preorderTraversal(null)) // []
