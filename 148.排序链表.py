"""
LeetCode Hot 100 - 第148题
题目：排序链表
描述：
    给你链表的头节点 head，请将其按升序排列并返回排序后的链表。

示例：
    输入：head = [4,2,1,3]
    输出：[1,2,3,4]

    输入：head = [-1,5,3,4,0]
    输出：[-1,0,3,4,5]

解题思路：
    方法一：提取数组排序 - O(n log n)
        提取所有节点值，排序，重建链表

    方法二：归并排序 - O(n log n)
        使用归并排序的思想

    方法三：插入排序 - O(n^2)
        逐个节点插入到正确的位置

时间复杂度：O(n log n)
空间复杂度：O(n) 或 O(1) - 归并排序可以做到 O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head):
        """
        排序链表（提取数组排序）

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 排序后的链表头节点
        """
        if not head or not head.next:
            return head

        # 提取所有节点值
        values = []
        current = head
        while current:
            values.append(current.val)
            current = current.next

        # 排序
        values.sort()

        # 重建链表
        result = ListNode(values[0])
        current = result
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next

        return result


# ============ 辅助函数 ============

def create_linked_list(arr):
    """
    从数组创建链表
    """
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """
    将链表转换为数组
    """
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# ============ 测试代码 ============

def test_sort_list():
    """
    测试排序链表函数
    """
    solution = Solution()

    test_cases = [
        ([4, 2, 1, 3], [1, 2, 3, 4]),
        ([-1, 5, 3, 4, 0], [-1, 0, 3, 4, 5]),
        ([], []),
        ([1], [1]),
        ([1, 1, 1, 1], [1, 1, 1, 1]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.sortList(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  期望: {expected}, 结果: {linked_list_to_list(result)}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_sort_list()
