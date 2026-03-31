"""
LeetCode Hot 100 - 第257题
题目：二叉树的所有路径
描述：
    给你一个二叉树的根节点 root，按任意顺序，返回所有从根节点到叶子节点的路径。
    叶子节点是指没有子节点的节点。

示例：
    输入：root = [1,2,3,null,5]
    输出：["1->2->5","1->3"]

    输入：root = [1]
    输出：["1"]

解题思路：
    方法：DFS - O(n)
        从根节点开始 DFS，记录当前路径
        到达叶子节点时，将当前路径加入结果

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
    def binaryTreePaths(self, root):
        """
        二叉树的所有路径（DFS）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            List[str] - 所有路径
        """
        if not root:
            return []

        result = []
        self.dfs(root, str(root.val), result)
        return result

    def dfs(self, node, path, result):
        """
        DFS 遍历

        Args:
            node: TreeNode - 当前节点
            path: str - 当前路径
            result: List[str] - 结果列表
        """
        # 如果是叶子节点，将路径加入结果
        if not node.left and not node.right:
            result.append(path)
            return

        # 递归遍历左右子树
        if node.left:
            self.dfs(node.left, path + "->" + str(node.left.val), result)
        if node.right:
            self.dfs(node.right, path + "->" + str(node.right.val), result)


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

def test_binary_tree_paths():
    """测试二叉树的所有路径函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, None, 5], ["1->2->5", "1->3"]),
        ([1], ["1"]),
        ([1, 2, 3], ["1->2", "1->3"]),
        ([], []),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.binaryTreePaths(root)
        print(f"测试{i + 1}: tree = {arr}")
        print(f"  结果: {result}, 期望: {expected}")
        print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_binary_tree_paths()
