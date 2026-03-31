"""
LeetCode Hot 100 - 第404题
题目：左叶子之和
描述：
    给定二叉树的根节点 root，返回所有左叶子之和。

示例：
    输入：root = [3,9,20,null,null,15,7]
    输出：24
    解释：在这个二叉树中，有两个左叶子，分别是 9 和 15，所以返回 9 + 15 = 24

    输入：root = [1]
    输出：1

解题思路：
    方法：DFS - O(n)
    递归遍历二叉树
    如果当前节点是左叶子（没有子节点且是父节点的左孩子），累加其值

时间复杂度：O(n)
空间复杂度：O(n) - 递归栈
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumOfLeftLeaves(self, root):
        """
        左叶子之和

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 所有左叶子之和
        """
        return self.dfs(root, False)

    def dfs(self, node, is_left):
        """
        DFS 遍历

        Args:
            node: TreeNode - 当前节点
            is_left: bool - 当前节点是否是左孩子

        Returns:
            int - 左叶子之和
        """
        if not node:
            return 0

        # 如果是叶子节点
        if not node.left and not node.right:
            # 如果是左孩子，返回其值
            return node.val if is_left else 0

        # 递归处理左右子树
        return self.dfs(node.left, True) + self.dfs(node.right, False)


# ============ 辅助函数 ============

def build_tree(arr):
    """从列表构建二叉树（层序遍历）"""
    if not arr:
        return None

    root = TreeNode(arr[0])
    queue = [root]
    i = 1

    while queue and i < len(arr):
        node = queue.pop(0)

        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1

        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1

    return root


# ============ 测试代码 ============

def test_sum_of_left_leaves():
    """测试左叶子之和函数"""
    solution = Solution()

    test_cases = [
        ([3, 9, 20, None, None, 15, 7], 24),
        ([1], 1),
        ([1, 2, 3, 4, 5], 4),
        ([1, 2, 3, 4, 5, 6, 7], 4 + 6),
        ([], 0),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.sumOfLeftLeaves(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_sum_of_left_leaves()
