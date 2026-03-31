"""
LeetCode Hot 100 - 第236题
题目：二叉树的最近公共祖先
描述：
    给定一个二叉树, 找到该树中两个指定节点的最近公共祖先。
    对于一个有父指针的树，任意两个节点存在唯一的最近公共祖先。

示例：
    输入：root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
    输出：3
    解释：节点 5 和节点 1 的最近公共祖先是节点 3。

    输入：root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
    输出：5
    解释：节点 5 和节点 4 的最近公共祖先是节点 5。因为根据定义最近公共祖先节点可以为节点本身。

解题思路：
    方法：递归 - O(n)
        如果当前节点等于 p 或 q，返回当前节点
        递归在左右子树中查找
        如果左右都找到了，说明当前节点是最近公共祖先
        否则返回非 None 的那一边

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
    def lowestCommonAncestor(self, root, p, q):
        """
        二叉树的最近公共祖先

        Args:
            root: TreeNode - 二叉树根节点
            p: TreeNode - 节点 p
            q: TreeNode - 节点 q

        Returns:
            TreeNode - 最近公共祖先
        """
        if not root:
            return None

        # 如果当前节点等于 p 或 q，返回当前节点
        if root == p or root == q:
            return root

        # 递归在左右子树中查找
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # 如果左右都找到了，说明当前节点是最近公共祖先
        if left and right:
            return root
        # 否则返回非 None 的那一边
        return left if left else right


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


def find_node(root, val):
    """在树中查找指定值的节点"""
    if not root:
        return None

    if root.val == val:
        return root

    left = find_node(root.left, val)
    if left:
        return left

    return find_node(root.right, val)


# ============ 测试代码 ============

def test_lowest_common_ancestor():
    """测试二叉树的最近公共祖先函数"""
    solution = Solution()

    test_cases = [
        ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1, 3),
        ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4, 5),
        ([1, 2, 3], 2, 3, 2),
    ]

    for i, (arr, p_val, q_val, expected) in enumerate(test_cases):
        root = build_tree(arr)
        p = find_node(root, p_val)
        q = find_node(root, q_val)
        result = solution.lowestCommonAncestor(root, p, q)
        result_val = result.val if result else None
        print(f"测试{i + 1}: p = {p_val}, q = {q_val}")
        print(f"  期望: {expected}, 结果: {result_val}")
        print(f"  {'✓ 通过' if result_val == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_lowest_common_ancestor()
