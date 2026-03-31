"""
LeetCode Hot 100 - 第108题
题目：将有序数组转换为二叉搜索树
描述：
    给你一个整数数组 nums，其中元素已经按升序排列，请你将其转换为一棵高度平衡二叉搜索树。
    高度平衡二叉树是一棵满足「每个节点的左右两个子树的高度差的绝对值不超过 1」的二叉树。

示例：
    输入：nums = [-10,-3,0,5,9]
    输出：[0,-3,9,-10,null,5]

    输入：nums = [1,3]
    输出：[3,1]

解题思路：
    方法：递归 - O(n)
        有序数组的中间元素作为根节点
        左半部分递归构建左子树
        右半部分递归构建右子树

时间复杂度：O(n)
空间复杂度：O(log n) - 递归栈（平衡树）
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums):
        """
        将有序数组转换为二叉搜索树（递归）

        Args:
            nums: List[int] - 有序数组

        Returns:
            TreeNode - 二叉搜索树根节点
        """
        return self.build(nums, 0, len(nums) - 1)

    def build(self, nums, left, right):
        """
        递归构建二叉搜索树

        Args:
            nums: List[int] - 有序数组
            left: int - 左边界
            right: int - 右边界

        Returns:
            TreeNode - 当前子树的根节点
        """
        if left > right:
            return None

        # 中间元素作为根节点
        mid = (left + right) // 2
        node = TreeNode(nums[mid])

        # 递归构建左右子树
        node.left = self.build(nums, left, mid - 1)
        node.right = self.build(nums, mid + 1, right)

        return node


# ============ 测试代码 ============

def test_sorted_array_to_bst():
    """测试将有序数组转换为二叉搜索树函数"""
    solution = Solution()

    test_cases = [
        ([-10, -3, 0, 5, 9], 3),
        ([1, 3], 2),
        ([1], 1),
[0, 1, 2, 3, 4, 5], 3),
    ]

    for i, (nums, expected_height) in enumerate(test_cases):
        root = solution.sortedArrayToBST(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  二叉搜索树构建完成")
        print()


if __name__ == "__main__":
    test_sorted_array_to_bst()
