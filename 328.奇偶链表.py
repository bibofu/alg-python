"""
LeetCode Hot 100 - 第328题
题目：奇偶链表
描述：
    给定单链表的头节点 head，将所有奇数位置索引的节点和偶数位置索引的节点分别组合在一起。
    第一个节点的索引被视为奇数，第二个节点的索引被视为偶数，以此类推。

    请注意：偶数组和奇数组的相对顺序应该与输入时保持一致。
    链表的第一个节点被视为奇数节点，第二个节点被视为偶数节点，以此类推。

示例：
    输入：head = [1, 2, 3, 4, 5]
    输出：[1, 3, 5, 2, 4]

    输入：head = [2, 1, 3, 5, 6, 4, 7]
    输出：[2, 3, 6, 7, 1, 5, 4]

解题思路：
    方法：迭代 - O(n)
    - 维护两个链表：奇数链表和偶数链表
    - 遍历原链表，奇数位置的节点接到奇数链表末尾，偶数位置的节点接到偶数链表末尾
    - 将偶数链表接到奇数链表末尾

时间复杂度：O(n)
空间复杂度：O(1)
"""

from typing import List, Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        奇偶链表

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 重排后的链表头节点
        """
        if not head:
            return None

        # 奇数链表头
        odd_head = head
        # 偶数链表头
        even_head = head.next if head.next else None

        # 奇数链表指针和偶数链表指针
        odd = odd_head
        even = even_head

        # 遍历原链表
        while even and even.next:
            # 将下一个奇数节点接到奇数链表
            odd.next = even.next
            odd = odd.next

            # 将下一个偶数节点接到偶数链表
            even.next = even.next.next
            even = even.next

        # 将偶数链表接到奇数链表末尾
        odd.next = even_head

        return odd_head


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

def test_odd_even_list():
    """测试奇偶链表函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], [1, 3, 5, 2, 4]),
        ([2, 1, 3, 5, 6, 4, 7], [2, 3, 6, 7, 1, 5, 4]),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([], []),
        ([1, 2, 3], [1, 3, 2]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.oddEvenList(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  期望: {expected}, 结果: {linked_list_to_list(result)}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_odd_even_list()
