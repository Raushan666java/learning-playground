// Pattern: Tree Traversal (DFS)
// Problem: Binary Tree Postorder Traversal (LeetCode 145)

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

function postorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = []
    const stack: TreeNode[] = []
    let lastVisited: TreeNode | null = null
    let curr = root
    while (curr || stack.length) {
        while (curr) {
            stack.push(curr)
            curr = curr.left
        }
        const peek = stack[stack.length - 1]
        if (peek.right && lastVisited !== peek.right) {
            curr = peek.right
        } else {
            result.push(peek.val)
            lastVisited = stack.pop()!
        }
    }
    return result
}

// Time: O(n), Space: O(n)

const tree = new TreeNode(1, null, new TreeNode(2, new TreeNode(3)))
console.log(postorderTraversal(tree)) // [3, 2, 1]
console.log(postorderTraversal(null)) // []
