"""
LeetCode Hot 100 - 第543题
题目：二叉树的直径
描述：
    给你一棵二叉树的根节点 root，返回这棵二叉树的直径长度。
    二叉树的直径是树中任意两个节点之间最长路径的长度。
    这条路径可能经过也可能不经过根节点 root。
    两节点之间路径的长度由它们之间边数表示。

示例：
    输入：root = [1,2,3,4,5]
    输出：3
    解释：最长路径是 4 -> 2 -> 1 -> 3 或者 5 -> 2 -> 1 -> 3，长度为 3

    输入：root = [1,2]
    输出：1

解题思路：
    方法：递归 - O(n)
        对于每个节点，计算其左子树的最大深度和右子树的最大深度
        经过该节点的最长路径 = 左子树深度 + 右子树深度
        更新全局最大直径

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
    def diameterOfBinaryTree(self, root):
        """
        二叉树的直径

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 二叉树的直径长度
        """
        self.max_diameter = 0
        self.depth(root)
        return self.max_diameter

    def depth(self, node):
        """
        计算节点的深度

        Args:
            node: TreeNode - 当前节点

        Returns:
            int - 节点的深度
        """
        if not node:
            return 0

        # 计算左右子树的深度
        left_depth = self.depth(node.left)
        right_depth = self.depth(node.right)

        # 更新最大直径
        self.max_diameter = max(self.max_diameter, left_depth + right_depth)

        # 返回当前节点的深度
        return max(left_depth, right_depth) + 1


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

def test_diameter_of_binary_tree():
    """
    测试二叉树的直径函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2], 1),
        ([], 0),
        ([1], 0),
        ([1, 2, 3, None, 4, None, 5], 4),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.diameterOfBinaryTree(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_diameter_of_binary_tree()
