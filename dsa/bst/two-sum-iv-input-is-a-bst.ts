// Pattern: BST + Two Pointers (Inorder)
// Problem: Two Sum IV — Input is a BST (LeetCode 653)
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

function findTarget(root: TreeNode | null, k: number): boolean {
    const vals: number[] = []
    function inorder(node: TreeNode | null): void {
        if (!node) return
        inorder(node.left)
        vals.push(node.val)
        inorder(node.right)
    }
    inorder(root)
    let left = 0, right = vals.length - 1
    while (left < right) {
        const sum = vals[left] + vals[right]
        if (sum === k) return true
        if (sum < k) left++
        else right--
    }
    return false
}

const bst = new TreeNode(5, new TreeNode(3, new TreeNode(2), new TreeNode(4)), new TreeNode(6, null, new TreeNode(7)))
console.log(findTarget(bst, 9))  // true (2 + 7)
console.log(findTarget(bst, 28)) // false
