"""
LeetCode Hot 100 - 第24题
题目：两两交换链表中的节点
描述：
    给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。
    你必须在不修改节点内部的值的情况下完成本题（即，只能进行节点交换）。

示例：
    输入：head = [1,2,3,4]
    输出：[2,1,4,3]

    输入：head = []
    输出：[]

    输入：head = [1]
    输出：[1]

解题思路：
    方法：迭代 - O(n)
        使用哑节点（dummy node）简化头节点处理
        每次处理两个节点，交换它们的位置

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head):
        """
        两两交换链表中的节点（迭代）

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 交换后的链表头节点
        """
        # 创建哑节点
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while prev.next and prev.next.next:
            # 获取需要交换的两个节点
            first = prev.next
            second = prev.next.next

            # 交换
            prev.next = second
            first.next = second.next
            second.next = first

            # 移动 prev 指针
            prev = first

        return dummy.next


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

def test_swap_pairs():
    """
    测试两两交换链表中的节点函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4], [2, 1, 4, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [2, 1, 3]),
        ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.swapPairs(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  结果: {linked_list_to_list(result)}, 期望: {expected}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_swap_pairs()
