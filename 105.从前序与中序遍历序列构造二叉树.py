"""
LeetCode Hot 100 - 第105题
题目：从前序与中序遍历序列构造二叉树
描述：
    给定两个整数数组 preorder 和 inorder，其中 preorder 是二叉树的先序遍历，
    inorder 是同一棵树的中序遍历，请构造二叉树并返回其根节点。

示例：
    输入: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
    输出: [3,9,20,null,null,15,7]

    输入: preorder = [-1], inorder = [-1]
    输出: [-1]

解题思路：
    方法：递归 - O(n)
        前序遍历：根 -> 左 -> 右
        中序遍历：左 -> 根 -> 右

        1. 前序遍历的第一个元素是根节点
        2. 在中序遍历中找到根节点的位置
        3. 中序遍历中，根节点左边是左子树，右边是右子树
        4. 递归构造左子树和右子树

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
    def buildTree(self, preorder, inorder):
        """
        从前序与中序遍历序列构造二叉树

        Args:
            preorder: List[int] - 前序遍历
            inorder: List[int] - 中序遍历

        Returns:
            TreeNode - 二叉树根节点
        """
        # 使用哈希表快速查找中序遍历中元素的位置
        inorder_map = {val: idx for idx, val in enumerate(inorder)}

        # 使用索引指示当前处理的子树范围
        self.pre_index = 0

        return self.build(preorder, inorder_map, 0, len(inorder) - 1)

    def build(self, preorder, inorder_map, in_start, in_end):
        """
        递归构造二叉树

        Args:
            preorder: List[int] - 前序遍历
            inorder_map: Dict[int, int] - 中序遍历值到索引的映射
            in_start: int - 中序遍历起始索引
            in_end: int - 中序遍历结束索引

        Returns:
            TreeNode - 当前子树的根节点
        """
        # 如果范围无效，返回 None
        if in_start > in_end:
            return None

        # 前序遍历的第一个元素是当前子树的根
        root_val = preorder[self.pre_index]
        self.pre_index += 1

        # 创建根节点
        root = TreeNode(root_val)

        # 在中序遍历中找到根节点的位置
        root_pos = inorder_map[root_val]

        # 递归构造左子树和右子树
        # 左子树在中序遍历中是 [in_start, root_pos-1]
        # 右子树在中序遍历中是 [root_pos+1, in_end]
        root.left = self.build(preorder, inorder_map, in_start, root_pos - 1)
        root.right = self.build(preorder, inorder_map, root_pos + 1, in_end)

        return root


# = ============ 测试代码 = ============

def test_build_tree():
    """测试构造二叉树函数"""
    solution = Solution()

    test_cases = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([-1], [-1]),
        ([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7]),
    ]

    for i, (preorder, inorder) in enumerate(test_cases):
        root = solution.buildTree(preorder, inorder)
        print(f"测试{i + 1}:")
        print(f"  前序: {preorder}")
        print(f"  中序: {inorder}")
        print(f"  树构造完成")
        print()


if __name__ == "__main__":
    test_build_tree()
