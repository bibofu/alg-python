"""
LeetCode Hot 100 - 第116题
题目：填充每个节点的下一个右侧节点指针
描述：
    给定一个完美二叉树，其所有叶子节点都在同一层，每个父节点都有两个子节点。
    填充它的每个 next 指针，让这个指针指向其下一个右侧节点。
    如果找不到下一个右侧节点，则将 next 指针设置为 NULL。
    初始状态下，所有 next 指针都需要设置为 NULL。

示例：
    输入：root = [1,2,3,4,5,6,7]
    输出：[1,#,2,3,#,4,5,6,7,#]
    解释：给定二叉树如图 A 所示，你的函数应该填充它的每个 next 指针，
         以指向其下一个右侧节点，如图 B 所示。

解题思路：
    方法一：BFS（层序遍历）- O(n)
        使用队列进行层序遍历
        每次处理一层的所有节点，连接它们的 next 指针

    方法二：利用已建立的 next 指针 - O(n)
        从每一层的最左节点开始，通过 next 指针遍历该层
        处理下一层的节点连接

时间复杂度：O(n)
空间复杂度：O(1) - 方法二
"""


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
        填充每个节点的下一个右侧节点指针（利用 next 指针）

        Args:
            root: Node - 二叉树根节点

        Returns:
            Node - 填充后的根节点
        """
        if not root:
            return root

        # 从第一层的最左节点开始
        leftmost = root

        while leftmost.left:
            # 遍历当前层的所有节点
            head = leftmost

            # 遍历到当前层的末尾
            while head:
                # 连接当前节点的两个子节点
                head.left.next = head.right

                # 如果当前节点有下一个节点，连接右子节点到下一个节点的左子节点
                if head.next:
                    head.right.next = head.next.left

                # 移动到下一个节点
                head = head.next

            # 移动到下一层的最左节点
            leftmost = leftmost.left

        return root


# ============ 辅助函数 ============

def build_tree(arr):
    """从列表构建完美二叉树（层序遍历）"""
    if not arr:
        return None

    # 创建所有节点
    nodes = [Node(val) if val is not None else None for val in arr]
    n = len(arr)

    # 连接父子关系
    for i in range(n):
        if nodes[i] is None:
            continue
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n:
            nodes[i].left = nodes[left]
        if right < n:
            nodes[i].right = nodes[right]

    return nodes[0]


def tree_to_list(root):
    """将树转换为列表用于输出"""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        level_size = len(queue)
        for _ in range(level_size):
            node = queue.pop(0)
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
    """测试填充每个节点的下一个右侧节点指针函数"""
    solution = Solution()

    test_cases = [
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
