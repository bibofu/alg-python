"""
LeetCode Hot 100 - 第109题
题目：有序链表转换二叉搜索树
描述：
    给定一个单链表的头节点，其中的元素按升序排列，
    将其转换为高度平衡的二叉搜索树。

示例：
    输入：head = [-10,-3,0,5,9]
    输出：[0,-3,9,-10,null,5]

    输入：head = []
    输出：[]

解题思路：
    方法：递归 - O(n)
        找到链表中点，以中点为根节点
        左半部分递归构建左子树
        右半部分递归构建右子树

时间复杂度：O(n)
空间复杂度：O(log n) - 递归栈（平衡树）
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedListToBST(self, head):
        """
        有序链表转换二叉搜索树

        Args:
            head: ListNode - 链表头节点

        Returns:
            TreeNode - 二叉搜索树根节点
        """
        return self.build(head, None)

    def build(self, left, right):
        """
        递归构建二叉搜索树

        Args:
            left: ListNode - 左边界
            right: ListNode - 右边界（不包含）

        Returns:
            TreeNode - 当前子树的根节点
        """
        if left == right:
            return None

        # 找中点（使用快慢指针）
        mid = self.get_mid(left, right)

        # 创建根节点
        root = TreeNode(mid.val)

        # 递归构建左右子树
        root.left = self.build(left, mid)
        root.right = self.build(mid.next, right)

        return root

    def get_mid(self, left, right):
        """
        找到链表中点

        Args:
            left: ListNode - 左边界
            right: ListNode - 右边界（不包含）

        Returns:
            ListNode - 中点节点
        """
        slow = fast = left
        while fast != right and fast.next != right:
            slow = slow.next
            fast = fast.next.next
        return slow


# ============ 辅助函数 ============

def create_linked_list(arr):
    """从数组创建链表"""
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# ============ 测试代码 ============

def test_sorted_list_to_bst():
    """测试有序链表转换二叉搜索树函数"""
    solution = Solution()

    test_cases = [
        ([-10, -3, 0, 5, 9], 3),
        ([], 0),
        ([0], 1),
        ([1, 2, 3], 2),
    ]

    for i, (arr, expected_height) in enumerate(test_cases):
        head = create_linked_list(arr)
        root = solution.sortedListToBST(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  二叉搜索树构建完成")
        print()


if __name__ == "__main__":
    test_sorted_list_to_bst()
