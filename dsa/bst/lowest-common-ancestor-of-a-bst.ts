// Pattern: BST LCA (Value Range)
// Problem: Lowest Common Ancestor of a BST (LeetCode 235)
// Time: O(h), Space: O(1)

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
    while (root) {
        if (p.val < root.val && q.val < root.val) root = root.left
        else if (p.val > root.val && q.val > root.val) root = root.right
        else return root
    }
    return null
}

const bst = new TreeNode(6,
    new TreeNode(2, new TreeNode(0), new TreeNode(4, new TreeNode(3), new TreeNode(5))),
    new TreeNode(8, new TreeNode(7), new TreeNode(9))
)
console.log(lowestCommonAncestor(bst, bst.left!, bst.right!)?.val) // 6
console.log(lowestCommonAncestor(bst, bst.left!, bst.left!.right!)?.val) // 2
