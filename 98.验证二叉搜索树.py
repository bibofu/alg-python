"""
LeetCode Hot 100 - 第98题
题目：验证二叉搜索树
描述：
    给你一个二叉树的根节点 root，判断它是否是一个有效的二叉搜索树。
    有效二叉搜索树定义如下：
        1. 节点的左子树只包含小于当前节点的数。
        2. 节点的右子树只包含大于当前节点的数。
        3. 所有左子树和右子树自身必须也是二叉搜索树。

示例：
    输入：root = [2,1,3]
    输出：true

    输入：root = [5,1,4,null,null,3,6]
    输出：false
    解释：根节点的值是 5 ，但是右子节点的值是 4 。

解题思路：
    方法一：递归 + 范围限制 - O(n)
        对于每个节点，维护一个有效范围 (lower, upper)
        左子节点的值必须在 (lower, node.val) 范围内
        右子节点的值必须在 (node.val, upper) 范围内

    方法二：中序遍历 - O(n)
        二叉搜索树的中序遍历结果应该是严格递增的
        在遍历过程中，检查当前值是否大于前一个值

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
    def isValidBST(self, root):
        """
        验证二叉搜索树（递归 + 范围限制）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            bool - 是否为有效的二叉搜索树
        """
        return self.validate(root, float('-inf'), float('inf'))

    def validate(self, node, lower, upper):
        """
        验证节点是否在有效范围内

        Args:
            node: TreeNode - 当前节点
            lower: float - 下界
            upper: float - 上界

        Returns:
            bool - 是否有效
        """
        # 空节点是有效的
        if not node:
            return True

        # 检查当前节点值是否在有效范围内
        if node.val <= lower or node.val >= upper:
            return False

        # 递归验证左右子树
        # 左子树的上界更新为当前节点值
        # 右子树的下界更新为当前节点值
        return (self.validate(node.left, lower, node.val) and
                self.validate(node.right, node.val, upper))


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

def test_is_valid_bst():
    """测试验证二叉搜索树函数"""
    solution = Solution()

    test_cases = [
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
        ([2, 2, 2], False),
        ([1], True),
        ([], True),
        ([5, 4, 6, None, None, 3, 7], False),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.isValidBST(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_valid_bst()
