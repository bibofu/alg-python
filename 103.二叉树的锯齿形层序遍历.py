"""
LeetCode Hot 100 - 第103题
题目：二叉树的锯齿形层序遍历
描述：
    给你二叉树的根节点 root，请你返回其节点值的锯齿形层序遍历。
    即先从左往右，再从右往左进行下一层交替往复，以此类推。

示例：
    输入：root = [3,9,20,null,null,15,7]
    输出：[[3],[20,9],[15,7]]

    输入：root = [1]
    输出：[[1]]

解题思路：
    方法：BFS - O(n)
        使用层序遍历
        根据层数决定从左到右还是从右到左

时间复杂度：O(n)
空间复杂度：O(n) - 队列和结果
"""

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root):
        """
        二叉树的锯齿形层序遍历（BFS）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[List[int]] - 锯齿形层序遍历结果
        """
        if not root:
            return []

        result = []
        queue = deque([root])
        level = 0

        while queue:
            # 获取当前层的节点数量
            level_size = len(queue)
            current_level = []

            for _ in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)

                # 将子节点加入队列
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            # 偶数层从左到右，奇数层从右到左
            if level % 2 == 1:
                current_level.reverse()

            result.append(current_level)
            level += 1

        return result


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

def test_zigzag_level_order():
    """测试二叉树的锯齿形层序遍历函数"""
    solution = Solution()

    test_cases = [
        ([3, 9, 20, None, None, 15, 7], [[3], [20, 9], [15, 7]]),
        ([1], [[1]]),
        ([1, 2, 3, 4, 5], [[1], [3, 2], [4, 5]]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.zigzagLevelOrder(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_zigzag_level_order()
