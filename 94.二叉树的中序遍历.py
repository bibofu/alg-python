"""
LeetCode Hot 100 - 第94题
题目：二叉树的中序遍历
描述：
    给定一个二叉树的根节点 root，返回它的中序遍历。
    中序遍历的顺序是：左子树 -> 根节点 -> 右子树

示例：
    输入：root = [1,null,2,3]
    输出：[1,3,2]

    输入：root = []
    输出：[]

    输入：root = [1]
    输出：[1]

解题思路：
    方法一：递归 - O(n)
        左 -> 根 -> 右

    方法二：迭代（栈）- O(n)
        使用栈模拟递归过程
        先一直向左走，将节点入栈
        当无法继续向左时，弹出栈顶元素，访问它，然后向右走

时间复杂度：O(n)
空间复杂度：O(n) - 递归栈或显式栈
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root):
        """
        二叉树的中序遍历（迭代法）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[int] - 中序遍历结果
        """
        result = []
        stack = []
        current = root

        # 当栈不为空或当前节点不为空时继续
        while stack or current:
            # 一直向左走，将节点入栈
            while current:
                stack.append(current)
                current = current.left

            # 弹出栈顶元素
            current = stack.pop()
            # 访问该节点
            result.append(current.val)
            # 向右走
            current = current.right

        return result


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

        # 左子节点
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1

        # 右子节点
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1

    return root


# = ============ 测试代码 = ============

def test_inorder_traversal():
    """测试二叉树的中序遍历函数"""
    solution = Solution()

    test_cases = [
        ([1, None, 2, 3], [1, 3, 2]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4, 5, 6, 7], [4, 2, 5, 1, 6, 3, 7]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.inorderTraversal(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_inorder_traversal()
