"""
LeetCode Hot 100 - 第124题
题目：二叉树中的最大路径和
描述：
    二叉树中的路径被定义为一条从树中任意节点出发，
    沿父节点-子节点连接，达到任意节点的序列。
    同一个节点在一条路径序列中至多出现一次。
    该路径至少包含一个节点，且不一定经过根节点。
    路径和是路径中各节点值的总和。
    给你一个二叉树的根节点 root，返回其最大路径和。

示例：
    输入：root = [1,2,3]
    输出：6
    解释：最优路径是 2 -> 1 -> 3，路径和为 2 + 1 + 3 = 6

    输入：root = [-10,9,20,null,null,15,7]
    输出：42
    解释：最优路径是 15 -> 20 -> 7，路径和为 15 + 20 + 7 = 42

解题思路：
    方法：递归 - O(n)
        对于每个节点，计算从该节点出发的能贡献给父节点的最大路径和：
        max_gain = max(node.val, node.val + max_gain_left, node.val + max_gain_right)

        同时计算以该节点为转折点的最大路径和：
        max_path = node.val + max_gain_left + max_gain_right

        更新全局最大路径和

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
    def maxPathSum(self, root):
        """
        二叉树中的最大路径和

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 最大路径和
        """
        self.max_sum = float('-inf')
        self.max_gain(root)
        return self.max_sum

    def max_gain(self, node):
        """
        计算从该节点出发的能贡献给父节点的最大路径和

        Args:
            node: TreeNode - 当前节点

        Returns:
            int - 能贡献给父节点的最大路径和
        """
        if not node:
            return 0

        # 递归计算左右子树的最大贡献
        # 如果贡献为负，则不使用（取0）
        left_gain = max(0, self.max_gain(node.left))
        right_gain = max(0, self.max_gain(node.right))

        # 计算以当前节点为转折点的最大路径和
        current_path_sum = node.val + left_gain + right_gain
        self.max_sum = max(self.max_sum, current_path_sum)

        # 返回能贡献给父节点的最大路径和
        # 只能选择左边或右边，不能两边都选
        return node.val + max(left_gain, right_gain)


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

def test_max_path_sum():
    """测试二叉树中的最大路径和函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3], 6),
        ([-10, 9, 20, None, None, 15, 7], 42),
        ([-3], -3),
        ([1, -2, 3], 4),
        ([1, 2, 3, -1, -2, -3, -4], 6),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.maxPathSum(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_path_sum()
