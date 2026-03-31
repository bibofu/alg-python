"""
LeetCode Hot 100 - 第100题
题目：相同的树
描述：
    给你两棵二叉树的根节点 p 和 q，编写一个函数来检验这两棵树是否相同。
    如果两个树在结构上相同，并且节点具有相同的值，则认为它们是相同的。

示例：
    输入：p = [1,2,3], q = [1,2,3]
    输出：true

    输入：p = [1,2], q = [1,null,2]
    输出：false

    输入：p = [1,2,1], q = [1,1,2]
    输出：false

解题思路：
    方法：递归 - O(n)
        两棵树相同的条件：
        1. 两个空树相同
        2. 一个空树一个非空树不相同
        3. 根节点值相等，且左子树相同，且右子树相同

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
    def isSameTree(self, p, q):
        """
        相同的树（递归）

        Args:
            p: TreeNode - 第一棵树的根节点
            q: TreeNode - 第二棵树的根节点

        Returns:
            bool - 两棵树是否相同
        """
        # 两个空树相同
        if not p and not q:
            return True

        # 一个空树一个非空树不相同
        if not p or not q:
            return False

        # 根节点值相等，且左子树相同，且右子树相同
        return (p.val == q.val and
                self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))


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

def test_is_same_tree():
    """测试相同的树函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3], [1, 2, 3], True),
        ([1, 2], [1, None, 2], False),
        ([1, 2, 1], [1, 1, 2], False),
        ([], [], True),
    ]

    for i, (arr1, arr2, expected) in enumerate(test_cases):
        p = build_tree(arr1)
        q = build_tree(arr2)
        result = solution.isSameTree(p, q)
        print(f"测试{i + 1}: p = {arr1}, q = {arr2}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_same_tree()
