// Pattern: BST Rebuild from Inorder
// Problem: Balance a Binary Search Tree (LeetCode 1382)
// Time: O(n), Space: O(n)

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

function balanceBST(root: TreeNode | null): TreeNode | null {
    const vals: number[] = []
    function inorder(node: TreeNode | null): void {
        if (!node) return
        inorder(node.left)
        vals.push(node.val)
        inorder(node.right)
    }
    inorder(root)

    function build(l: number, r: number): TreeNode | null {
        if (l > r) return null
        const mid = (l + r) >>> 1
        const node = new TreeNode(vals[mid])
        node.left = build(l, mid - 1)
        node.right = build(mid + 1, r)
        return node
    }
    return build(0, vals.length - 1)
}

function inorder(root: TreeNode | null): number[] {
    if (!root) return []
    return [...inorder(root.left), root.val, ...inorder(root.right)]
}

const skewed = new TreeNode(1, null, new TreeNode(2, null, new TreeNode(3, null, new TreeNode(4))))
const balanced = balanceBST(skewed)
console.log(inorder(balanced)) // [1, 2, 3, 4]
