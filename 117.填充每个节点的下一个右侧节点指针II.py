"""
LeetCode Hot 100 - 第117题
题目：填充每个节点的下一个右侧节点指针 II
描述：
    给定一个二叉树，填充它的每个 next 指针，让这个
    指针指向其下一个右侧节点。如果找不到下一个右侧节点，则将 next 指针设置为 NULL。
    初始状态下，所有 next 指针都需要设置为 NULL。
    进阶：你只能使用常量级额外空间。
    使用递归解题也符合要求，递归调用的栈空间不算做额外空间复杂度。

示例：
    输入：root = [1,2,3,4,5,null,7]
    输出：[1,#,2,3,#,4,5,7,#]
    解释：给定二叉树如图 A 所示，你的函数应该填充它的每个 next 指针，
         以指向其下一个右侧节点，如图 B 所示。序列化输出按层序遍历排列，
         并用 '#' 表示指向 None 的 next 指针。

解题思路：
    方法：BFS（层序遍历）- O(n)
        使用队列进行层序遍历
        每次处理一层的所有节点，连接它们的 next 指针
        需要处理空节点的情况

时间复杂度：O(n)
空间复杂度：O(n) - 队列
"""

from collections import deque


# Definition for a binary tree node with next pointer.
class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root):
        """
        填充每个节点的下一个右侧节点指针 II（BFS）

        Args:
            root: Node - 二叉树根节点

        Returns:
            Node - 填充后的根节点
        """
        if not root:
            return root

        queue = deque([root])

        while queue:
            level_size = len(queue)

            # 处理当前层的所有节点
            for i in range(level_size):
                node = queue.popleft()

                # 连接 next 指针
                if i < level_size - 1:
                    node.next = queue[0]
                else:
                    node.next = None

                # 将子节点加入队列
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return root


# ============ 辅助函数 ============

def build_tree(arr):
    """从列表构建二叉树（层序遍历）"""
    if not arr:
        return None

    root = Node(arr[0])
    queue = [root]
    i = 1

    while queue and i < len(arr):
        node = queue.pop(0)

        if i < len(arr) and arr[i] is not None:
            node.left = Node(arr[i])
            queue.append(node.left)
        i += 1

        if i < len(arr) and arr[i] is not None:
            node.right = Node(arr[i])
            queue.append(node.right)
        i += 1

    return root


def tree_to_list(root):
    """将树转换为列表用于输出"""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        level_size = len(queue)
        for _ in range(level_size):
            node = queue.popleft()
            if node:
                result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            else:
                result.append(None)

    # 去掉末尾的 None
    while result and result[-1] is None:
        result.pop()

    return result


# ============ 测试代码 ============

def test_connect():
    """测试填充每个节点的下一个右侧节点指针 II 函数"""
    solution = Solution()

    test_cases = [
        [1, 2, 3, 4, 5, None, 7],
        [1, 2, 3, 4, 5, 6, 7],
        [1],
        [],
    ]

    for i, arr in enumerate(test_cases):
        root = build_tree(arr)
        solution.connect(root)
        print(f"测试{i + 1}:")
        print(f"  输入: {arr}")
        print(f"  树结构已填充 next 指针")
        print()


if __name__ == "__main__":
    test_connect()
