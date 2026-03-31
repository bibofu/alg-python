"""
LeetCode Hot 100 - 第206题
题目：反转链表
描述：
    给你单链表的头节点 head，请你反转链表，并返回反转后的链表。

示例：
    输入：head = [1,2,3,4,5]
    输出：[5,4,3,2,1]

    输入：head = []
    输出：[]

    输入：head = [1]
    输出：[1]

解题思路：
    方法：迭代 - O(n)
        使用三个指针：prev, current, next
        反转每个节点的指向

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):
        """
        反转链表（迭代）

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 反转后的链表头节点
        """
        prev = None
        current = head

        while current:
            # 保存下一个节点
            next_node = current.next
            # 反转当前节点的指向
            current.next = prev
            # 移动指针
            prev = current
            current = next_node

        return prev


# = ============ 辅助函数 = ============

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


# = ============ 测试代码 = ============

def test_reverse_list():
    """
    测试反转链表函数
    """
    solution = Solution()

    test_cases = [
        [1, 2, 3, 4, 5],
        [],
        [1],
        [1, 2],
    ]

    for i, arr in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.reverseList(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  反转后: {linked_list_to_list(result)}")
        print()


if __name__ == "__main__":
    test_reverse_list()
