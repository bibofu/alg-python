"""
LeetCode Hot 100 - 第337题
题目：打家劫舍 III
描述：
    小偷又发现了一个新的可行窃的地区。这个地区只有一个入口，
    我们称之为 root。除了 root 之外，每栋房子有且只有一个父房子。
    一经闯入直接连通的房子（父房子和子房子）将报警。
    给定代表这个地区房子的树状结构，计算小偷一晚能盗取的最高金额。

示例：
    输入：root = [3,2,3,null,3,null,1]
    输出：7
    解释：小偷一晚能够盗取的最高金额 = 3 + 3 + 1 = 7

    输入：root = [3,4,5,1,3,null,1]
    输出：9
    解释：小偷一晚能够盗取的最高金额 = 4 + 5 = 9

解题思路：
    方法：树形动态规划 - O(n)
        对于每个节点，我们有两个选择：
        1. 偷当前节点：不能偷左右子节点，金额 = node.val + dp_left[0] + dp_right[0]
        2. 不偷当前节点：可以偷左右子节点，金额 = max(dp_left) + max(dp_right)

        返回 [不偷当前节点的最大金额, 偷当前节点的最大金额]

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
    def rob(self, root):
        """
        打家劫舍 III（树形动态规划）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            int - 能盗取的最高金额
        """
        # 返回 [不偷当前节点的最大金额, 偷当前节点的最大金额]
        result = self.rob_helper(root)
        return max(result)

    def rob_helper(self, node):
        """
        递归计算当前节点两种情况的最大金额

        Args:
            node: TreeNode - 当前节点

        Returns:
            List[int] - [不偷当前节点的最大金额, 偷当前节点的最大金额]
        """
        if not node:
            return [0, 0]

        # 递归计算左右子节点
        left = self.rob_helper(node.left)
        right = self.rob_helper(node.right)

        # 不偷当前节点：可以偷左右子节点
        not_rob = max(left) + max(right)

        # 偷当前节点：不能偷左右子节点
        rob = node.val + left[0] + right[0]

        return [not_rob, rob]


# = ============ 辅助函数 = ============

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


# = ============ 测试代码 = ============

def test_rob():
    """
    测试打家劫舍 III 函数
    """
    solution = Solution()

    test_cases = [
        ([3, 2, 3, None, 3, None, 1], 7),
        ([3, 4, 5, 1, 3, None, 1], 9),
        ([4, 1, None, 3, None, None, None, 2], 7),
        ([1], 1),
        ([], 0),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.rob(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_rob()
