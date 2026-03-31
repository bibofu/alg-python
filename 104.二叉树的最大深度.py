"""
LeetCode Hot 100 - 第104题
题目：二叉树的最大深度
描述：
    给定一个二叉树 root，返回其最大深度。
    二叉树的深度为根节点到最远叶子节点的最长路径上的节点数。

示例：
    输入：root = [3,9,20,null,null,15,7]
    输出：3

    输入：root = [1,null,2]
    输出：2

解题思路：
    方法一：递归 - O(n)
        最大深度 = max(左子树深度, 右子树深度) + 1

    方法二：BFS（层序遍历）- O(n)
        层数即为最大深度

时间复杂度：O(n)
空间复杂度：O(n) - 递归栈或队列
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root):
        """
        二叉树的最大深度（递归）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 最大深度
        """
        # 空树深度为 0
        if not root:
            return 0

        # 最大深度 = max(左子树深度, 右子树深度) + 1
        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1


# = ============ 辅助函数 = ============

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


# = ============ 测试代码 = ============

def test_max_depth():
    """测试二叉树的最大深度函数"""
    solution = Solution()

    test_cases = [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
        ([], 0),
        ([1], 1),
        ([1, 2, 3, 4, 5, 6, 7], 3),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.maxDepth(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_depth()
