"""
LeetCode Hot 100 - 第222题
题目：完全二叉树的节点个数
描述：
    给你一棵完全二叉树的根节点 root，求出该树的节点个数。
    完全二叉树的定义：在完全二叉树中，除了最底层节点可能没填满外，
    其余每层节点数都达到最大值，且最下面一层的节点都集中在该层最左边的若干位置。

示例：
    输入：root = [1,2,3,4,5,6]
    输出：6

解题思路：
    方法一：BFS - O(n)
        层序遍历，统计节点数

    方法二：BFS + 剪枝 - O(log n * log n)
        在完全二叉树中，如果某一层有节点缺失，那么后面的层都不会有节点
        所以一旦发现某个节点没有左子或右子节点，就停止遍历

时间复杂度：O(log n * log n) - 方法二
空间复杂度：O(1)
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root):
        """
        完全二叉树的节点个数（BFS + 剪枝）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 节点个数
        """
        if not root:
            return 0

        from collections import deque

        queue = deque([root])
        count = 0
        has_missing = False  # 是否发现缺失节点

        while queue:
            level_size = len(queue)

            # 处理当前层的所有节点
            for _ in range(level_size):
                node = queue.popleft()

                # 如果之前已经发现缺失，但当前节点还存在
                # 说明不是完全二叉树，停止遍历
                if has_missing:
                    return count

                # 当前节点存在，继续处理
                count += 1

                # 将子节点加入队列
                if node.left:
                    queue.append(node.left)
                else:
                    # 发现左子节点缺失
                    has_missing = True

                if node.right:
                    queue.append(node.right)
                else:
                    # 发现右子节点缺失
                    has_missing = True

        return count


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

def test_count_nodes():
    """测试完全二叉树的节点个数函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5, 6], 6),
        ([], 0),
        ([1], 1),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.countNodes(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_count_nodes()
