"""
LeetCode Hot 100 - 第226题
题目：翻转二叉树
描述：
    给你一棵二叉树的根节点 root，翻转这棵二叉树，并返回其根节点。

示例：
    输入：root = [4,2,7,1,3,6,9]
    输出：[4,7,2,9,6,3,1]

解题思路：
    方法：递归 - O(n)
        交换左右子树
        递归处理左右子树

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
    def invertTree(self, root):
        """
        翻转二叉树

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            TreeNode - 翻转后的根节点
        """
        if not root:
            return None

        # 交换左右子树
        root.left, root.right = root.right, root.left

        # 递归处理左右子树
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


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


def tree_to_list(root):
    """将树转换为列表（层序遍历）"""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # 去掉末尾的 None
    while result and result[-1] is None:
        result.pop()

    return result


# ============ 测试代码 ============

def test_invert_tree():
    """测试翻转二叉树函数"""
    solution = Solution()

    test_cases = [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 3, None, 1], [2, None, 3, None, None, 1]),
        ([], []),
        ([1], [1]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        solution.invertTree(root)
        result = tree_to_list(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_invert_tree()
