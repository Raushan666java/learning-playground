// Pattern: Tree Construction (Divide & Conquer)
// Problem: Construct Binary Tree from Preorder and Inorder (LeetCode 105)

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

function buildTree(preorder: number[], inorder: number[]): TreeNode | null {
    const map = new Map<number, number>()
    for (let i = 0; i < inorder.length; i++) {
        map.set(inorder[i], i)
    }
    let preIdx = 0
    function build(left: number, right: number): TreeNode | null {
        if (left > right) return null
        const val = preorder[preIdx++]
        const node = new TreeNode(val)
        const mid = map.get(val)!
        node.left = build(left, mid - 1)
        node.right = build(mid + 1, right)
        return node
    }
    return build(0, inorder.length - 1)
}

// Time: O(n), Space: O(n)

console.log(buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]))
console.log(buildTree([-1], [-1]))
