// Pattern: Tree Traversal (DFS)
// Problem: Binary Tree Inorder Traversal (LeetCode 94)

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

function inorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = []
    const stack: TreeNode[] = []
    let curr = root
    while (curr || stack.length) {
        while (curr) {
            stack.push(curr)
            curr = curr.left
        }
        curr = stack.pop()!
        result.push(curr.val)
        curr = curr.right
    }
    return result
}

// Time: O(n), Space: O(n)

const tree = new TreeNode(1, null, new TreeNode(2, new TreeNode(3)))
console.log(inorderTraversal(tree)) // [1, 3, 2]
console.log(inorderTraversal(null)) // []
