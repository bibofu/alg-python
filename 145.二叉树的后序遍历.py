"""
LeetCode Hot 100 - 第145题
题目：二叉树的后序遍历
描述：
    给你一棵二叉树的根节点 root，返回它节点值的 后序遍历。

示例：
    输入：root = [1,null,2,3]
    输出：[3,2,1]

解题思路：
    方法：递归 - O(n)
        后序遍历的顺序是：左 -> 右 -> 根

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
    def postorderTraversal(self, root):
        """
        二叉树的后序遍历（递归）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[int] - 后序遍历结果
        """
        result = []
        self.postorder(root, result)
        return result

    def postorder(self, node, result):
        """
        后序遍历

        Args:
            node: TreeNode - 当前节点
            result: List[int] - 结果列表
        """
        if not node:
            return

        # 遍历左子树
        self.postorder(node(node.left, result)
        # 遍历右子树
        self.postorder(node.right, result)
        # 访问根节点
        result.append(node.val)


# ============ 辅助函数 ============

def build_tree(arr):
    """
    从列表构建二叉树（层序遍历）
    """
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

def test_postorder_traversal():
    """
    测试二叉树的后序遍历函数
    """
    solution = Solution()

    test_casesaring = [
        ([1, None, 2, 3], [3, 2, 1]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4, 5, 6, 7], [4, 5, 2, 6, 7, 3, 1]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.postorderTraversal(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_postorder_traversal()
