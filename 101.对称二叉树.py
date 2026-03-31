"""
LeetCode Hot 100 - 第101题
题目：对称二叉树
描述：
    给你一个二叉树的根节点 root，检查它是否轴对称。

示例：
    输入：root = [1,2,2,3,4,4,3]
    输出：true
    解释：二叉树 [1,2,2,3,4,4,3] 是对称的。

    输入：root = [1,2,2,null,3,null,3]
    输出：false

解题思路：
    方法：递归 - O(n)
        两棵树对称的条件：
        1. 两个根节点的值相等
        2. 左树的左子树和右树的右子子对称
        3. 左树的右子树和右树的左子树对称

        特殊情况：
        - 两个空树对称
        - 一个空树一个非空树不对称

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
    def isSymmetric(self, root):
        """
        对称二叉树

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            bool - 是否轴对称
        """
        if not root:
            return True
        return self.is_mirror(root.left, root.right)

    def is_mirror(self, left, right):
        """
        判断两棵树是否互为镜像

        Args:
            left: TreeNode - 左树
            right: TreeNode - 右树

        Returns:
            bool - 是否互为镜像
        """
        # 两个空树对称
        if not left and not right:
            return True
        # 一个空树一个非空树不对称
        if not left or not right:
            return False
        # 根节点值相等，且左右子树互为镜像
        return (left.val == right.val and
                self.is_mirror(left.left, right.right) and
                self.is_mirror(left.right, right.left))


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

def test_is_symmetric():
    """测试对称二叉树函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 2, 3, 4, 4, 3], True),
        ([1, 2, 2, None, 3, None, 3], False),
        ([], True),
        ([1], True),
        ([1, 2, 3], False),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.isSymmetric(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_symmetric()
