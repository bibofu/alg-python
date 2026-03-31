"""
LeetCode Hot 100 - 第143题
题目：重排链表
描述：
    给定一个单链表 L 的头节点 head，单链表 L 表示为：
        L0 → L1 → … → Ln-1 → Ln
    请将其重新排列后变为：
        L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …
    不能只是单纯的改变节点内部的值，而是需要实际的进行节点交换。

示例：
    输入：head = [1,2,3,4]
    输出：[1,4,2,3]

    输入：head = [1,2,3,4,5]
    输出：[1,5,2,4,3]

解题思路：
    方法：快慢指针 + 反转链表 - O(n)
        1. 使用快慢指针找到链表中点
        2. 反转后半部分链表
        3. 交替合并两个链表

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head):
        """
        重排链表

        Args:
            head: ListNode - 链表头节点
        """
        if not head or not head.next:
            return

        # 1. 找到链表中点
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. 反转后半部分链表
        second = self.reverse(slow.next)
        slow.next = None  # 断开两个链表

        # 3. 交替合并两个链表
        first = head
        while second:
            # 保存下一节点
            first_next = first.next
            second_next = second.next

            # 连接
            first.next = second
            second.next = first_next

            # 移动指针
            first = first_next
            second = second_next

    def reverse(self, head):
        """
        反转链表

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 反转后的链表头节点
        """
        prev = None
        current = head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        return prev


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


def linked_list_to_list(head):
    """将链表转换为数组"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# ============ 测试代码 ============

def test_reorder_list():
    """测试重排链表函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4], [1, 4, 2, 3]),
        ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
        ([1], [1]),
        ([1, 2], [1, 2]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        solution.reorderList(head)
        result = linked_list_to_list(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  结果: {result}, 期望: {expected}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_reorder_list()
