"""
LeetCode Hot 100 - 第114题
题目：二叉树展开为链表
描述：
    给你二叉树的根结点 root，请你将它展开为一个单链表。
    展开后的单链表应该同样使用 TreeNode，其中 right 子指针指向链表中下一个结点，
    而左子指针始终为 null。
    展开后的单链表应该与二叉树前序遍历的顺序相同。

示例：
    输入：root = [1,2,5,3,4,null,6]
    输出：[1,null,2,null,3,null,4,null,5,null,6]

    输入：root = []
    输出：[]

    输入：root = [0]
    输出：[0]

解题思路：
    方法一：递归（后序遍历）- O(n)
        1. 先展开左子树和右子树
        2. 将右子树接到左子树的末尾
        3. 将左子树移到右边

    方法二：迭代（前序遍历）- O(n)
        模拟前序遍历，将右子树暂存到栈中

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
    def flatten(self, root):
        """
        二叉树展开为链表（递归）

        Args:
            root: TreeNode - 二叉树根节点

        Returns:
            None - 就地修改
        """
        if not root:
            return

        # 先展开左子树和右子树
        self.flatten(root.left)
        self.flatten(root.right)

        # 暂存右子树
        right = root.right

        # 将左子树移到右边
        root.right = root.left
        root.left = None

        # 找到当前右子树（原左子树）的末尾节点
        current = root
        while current.right:
            current = current.right

        # 将原来的右子树接到末尾
        current.right = right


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


def tree_to_list(root):
    """将展开后的链表转换为列表"""
    result = []
    current = root
    while current:
        result.append(current.val)
        if current.left is not None:
            result.append("left_not_null")
        current = current.right
    return result


# = ============ 测试代码 = ============

def test_flatten():
    """测试二叉树展开为链表函数"""
    solution = Solution()

    test_cases = [
        [1, 2, 5, 3, 4, None, 6],
        [],
        [0],
        [1, 2, 3, 4, 5, 6],
    ]

    for i, arr in enumerate(test_cases):
        root = build_tree(arr)
        print(f"测试{i + 1}: tree = {arr}")
        solution.flatten(root)
        result = tree_to_list(root)
        print(f"  展开后: {result}")
        print(f"  检查左子节点: {'✓ 通过' if 'left_not_null' not in result else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_flatten()
