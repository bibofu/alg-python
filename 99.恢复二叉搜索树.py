"""
LeetCode Hot 100 - 第99题
题目：恢复二叉搜索树
描述：
    给你二叉搜索树中序遍历的序列 preorder，
    请你将其恢复为平衡的二叉搜索树。
    假设中序遍历的序列和前序遍历的序列的元素值相同。

示例：
    输入：preorder = [1,2,3]
    输出：[2,1,3] 或 [3,1,2]

解题思路：
    方法：递归 - O(n)
    排序数组
    使用第108题的方法（将有序数组转换为平衡二叉搜索树）

时间复杂度：O(n)
空间复杂度：O(log n)
"""

from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def balanceBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        恢复二叉搜索树

        Args:
            root: TreeNode - 二叉搜索树根节点

        Returns:
            TreeNode - 平衡后的二叉搜索树根节点
        """
        # 中序遍历获取有序数组
        inorder = []
        self.inorder_traversal(root, inorder)

        # 使用第108题的方法重建平衡二叉搜索树
        return self.build(inorder, 0, len(inorder) - 1)

    def inorder_traversal(self, node, result):
        """
        中序遍历

        Args:
            node: TreeNode - 当前节点
            result: List[int] - 结果列表
        """
        if not node:
            return

        self.inorder_traversal(node.left, result)
        result.append(node.val)
        self.inorder_traversal(node.right, result)

    def build(self, nums, left, right):
        """
        递归构建平衡二叉搜索树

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

def test_balance_bst():
    """测试恢复二叉搜索树函数"""
    solution = Solution()

    test_cases = [
        [1, 2, 3],
        [1, 2, 3, 4, 5, 6, 7],
        [1],
        [],
        [2, 1, 3],
    ]

    for i, arr in enumerate(test_cases):
        root = build_tree(arr)
        print(f"测试{i + 1}: 输原树 = {arr}")
        result = solution.balanceBST(root)
        print(f"  平衡后的树结构已生成")
        print()


if __name__ == "__main__":
    test_balance_bst()
