// Pattern: Tree DFS (Recursive Search)
// Problem: Lowest Common Ancestor of a Binary Tree (LeetCode 236)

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

function lowestCommonAncestor(root: TreeNode | null, p: TreeNode, q: TreeNode): TreeNode | null {
    if (!root || root === p || root === q) return root
    const left = lowestCommonAncestor(root.left, p, q)
    const right = lowestCommonAncestor(root.right, p, q)
    if (left && right) return root
    return left || right
}

// Time: O(n), Space: O(h)

const tree = new TreeNode(3,
    new TreeNode(5, new TreeNode(6), new TreeNode(2, new TreeNode(7), new TreeNode(4))),
    new TreeNode(1, new TreeNode(0), new TreeNode(8))
)
const p = tree.left!   // 5
const q = tree.right!  // 1
console.log(lowestCommonAncestor(tree, p, q)?.val) // 3

const p2 = tree.left!.left!   // 6
const q2 = tree.left!.right!.right!  // 4
console.log(lowestCommonAncestor(tree, p2, q2)?.val) // 5
