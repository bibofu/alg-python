"""
LeetCode Hot 100 - 第987题（原题号：987，对应 LeetCode 314）
题目：二叉树的垂序遍历
描述：
    给你二叉树的根结点 root，请返回结点的垂序遍历（从上到下，列从左到右的顺序）。

示例：
    输入：root = [3,9,20,null,null,15,7]
    输出：[[9],[3,15],[20],[7]]

解题思路：
    方法：DFS + 哈希表 - O(n)
        使用 DFS 遍历树，记录每个列对应的节点列表
        使用哈希表存储（列：节点列表）
        同时记录最小列和最大列

时间复杂度：O(n)
空间复杂度：O(n)
"""

from collections import defaultdict, deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def verticalOrder(self, root):
        """
        二叉树的垂序遍历（BFS）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[List[int]] - 垂序遍历结果
        """
        if not root:
            return []

        # 哈希表：列 -> 节点列表
        columns = defaultdict(list)

        # BFS 队列：(节点, 列)
        queue = deque([(root, 0)])

        # 记录最小列和最大列
        min_col = 0
        max_col = 0

        while queue:
            node, col = queue.popleft()

            # 将节点加入对应列
            columns[col].append(node.val)

            # 更新列的范围
            min_col = min(min_col, col)
            max_col = max(max_col, col)

            # 将子节点加入队列
            if node.left:
                queue.append((node.left, col - 1))
            if node.right:
                queue.append((node.right, col + 1))

        # 按列的顺序返回结果
        result = []
        for col in range(min_col, max_col + 1):
            result.append(columns[col])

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

def test_vertical_order():
    """
    测试二叉树的垂序遍历函数
    """
    solution = Solution()

    test_cases = [
        ([3, 9, 20, None, None, 15, 7], [[9], [3, 15], [20], [7]]),
        ([1, 2, 3, 4, 5, 6, 7], [[4], [2], [1, 5, 6], [3], [7]]),
        ([], []),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.verticalOrder(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  结果: {result}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_vertical_order()
