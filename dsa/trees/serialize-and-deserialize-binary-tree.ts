// Pattern: Tree Serialization (Preorder + Null Markers)
// Problem: Serialize and Deserialize Binary Tree (LeetCode 297)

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

class Codec {
    serialize(root: TreeNode | null): string {
        const result: string[] = []
        function dfs(node: TreeNode | null): void {
            if (!node) { result.push('null'); return }
            result.push(String(node.val))
            dfs(node.left)
            dfs(node.right)
        }
        dfs(root)
        return result.join(',')
    }

    deserialize(data: string): TreeNode | null {
        const values = data.split(',')
        let i = 0
        function dfs(): TreeNode | null {
            if (values[i] === 'null') { i++; return null }
            const node = new TreeNode(parseInt(values[i]))
            i++
            node.left = dfs()
            node.right = dfs()
            return node
        }
        return dfs()
    }
}

// Time: O(n), Space: O(n)

const codec = new Codec()
const tree = new TreeNode(1, new TreeNode(2), new TreeNode(3, new TreeNode(4), new TreeNode(5)))
const serialized = codec.serialize(tree)
console.log(serialized)
console.log(codec.deserialize(serialized))
