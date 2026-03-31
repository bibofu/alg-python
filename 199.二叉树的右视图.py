"""
LeetCode Hot 100 - 第199题
题目：二叉树的右视图
描述：
    给定一个二叉树的根节点 root，想象自己站在它的右侧，
    按照从顶部到底部的顺序，返回从右侧所能看到的节点值。

示例：
    输入：root = [1,2,3,null,5,null,4]
    输出：[1,3,4]

解题思路：
    方法：DFS + 深度记录 - O(n)
        使用 DFS 遍历树，记录每个深度最右边的节点
        先遍历右子树，再遍历左子树

时间复杂度：O(n)
空间复杂度：O(n)
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideView(self, root):
        """
        二叉树的右视图（DFS）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[int] - 右视图
        """
        result = []
        self.dfs(root, 0, result)
        return result

    def dfs(self, node, depth, result):
        """
        DFS 遍历

        Args:
            node: TreeNode - 当前节点
            depth: int - 当前深度
            result: List[int] - 结果列表
        """
        if not node:
            return

        # 如果当前深度等于结果列表长度，说明是该深度最右边的节点
        if depth == len(result):
            result.append(node.val)

        # 先遍历右子树，再遍历左子树
        self.dfs(node.right, depth + 1, result)
        self.dfs(node.left, depth + 1, result)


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

def test_right_side_view():
    """
    测试二叉树的右视图函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, None, 3], [1, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4], [1, 3, 4]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.rightSideView(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_right_side_view()
