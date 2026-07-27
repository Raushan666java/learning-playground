// Pattern: BST Controlled Inorder (Stack)
// Problem: Binary Search Tree Iterator (LeetCode 173)
// Time: O(1) average next/hasNext, Space: O(h)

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

class BSTIterator {
    private stack: TreeNode[] = []

    constructor(root: TreeNode | null) {
        this._pushLeft(root)
    }

    private _pushLeft(node: TreeNode | null): void {
        while (node) {
            this.stack.push(node)
            node = node.left
        }
    }

    next(): number {
        const node = this.stack.pop()!
        this._pushLeft(node.right)
        return node.val
    }

    hasNext(): boolean {
        return this.stack.length > 0
    }
}

const bst = new TreeNode(7, new TreeNode(3), new TreeNode(15, new TreeNode(9), new TreeNode(20)))
const it = new BSTIterator(bst)
console.log(it.next())    // 3
console.log(it.next())    // 7
console.log(it.hasNext()) // true
console.log(it.next())    // 9
console.log(it.hasNext()) // true
console.log(it.next())    // 15
console.log(it.hasNext()) // true
console.log(it.next())    // 20
console.log(it.hasNext()) // false
