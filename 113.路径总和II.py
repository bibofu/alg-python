"""
LeetCode Hot 100 - 第113题
题目：路径总和 II
描述：
    给你二叉树的根节点 root 和一个整数目标和 targetSum，
    找出所有从根节点到叶子节点路径总和等于给定目标和的路径。
    叶子节点是指没有子节点的节点。

示例：
    输入：root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
    输出：[[5,4,11,2],[5,8,4,5]]

    输入：root = [1,2,3), targetSum = 5
    输出：[]

解题思路：
    方法：DFS - O(n)
        从根节点开始 DFS，记录当前路径和当前路径
        到达叶子节点时，检查路径和是否等于目标和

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
    def pathSum(self, root, targetSum):
        """
        �径总和 II

        Args:
            root: TreeNode - 二叉树根节点
            targetSum: int - 目标和

        Returns:
            List[List[int]] - 所有满足条件的路径
        """
        result = []
        if not root:
            return result
        self.dfs(root, targetSum, [], result)
        return result

    def dfs(self, node, remaining, path, result):
        """
        DFS 遍历

        Args:
            node: TreeNode - 当前节点
            remaining: int - 剩余需要的和
            path: List[int] - 当前路径
            result: List[List[int]] - 结果列表
        """
        # 添加当前节点到路径
        path.append(node.val)

        # 剩余需要的和
        remaining -= node.val

        # 如果是叶子节点
        if not node.left and not node.right:
            # 如果剩余为 0，找到满足条件的路径
            if remaining == 0:
                result.append(path[:])
        else:
            # 递归遍历左右子树
            if node.left:
                self.dfs(node.left, remaining, path, result)
            if node.right:
                self.dfs(node.right, remaining, path, result)

        # 回溯
        path.pop()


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

def test_path_sum():
    """测试路径总和 II 函数"""
    solution = Solution()

    test_cases = [
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 22, 2),
        ([1, 2, 3], 5, 0),
        ([1, 2, 3], 3, 1),
        ([], 0, 0),
    ]

    for i, (arr, targetSum, expected_count) in enumerate(test_cases):
        root = build_tree(arr)
        result = solution.pathSum(root, targetSum)
        print(f"测试{i + 1}: tree = {arr}, targetSum = {targetSum}")
        print(f"  期望数量: {expected_count}, {len(result)}")
        print(f"  结果: {result}")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_path_sum()
