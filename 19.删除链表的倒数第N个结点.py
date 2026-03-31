"""
LeetCode Hot 100 - 第19题
题目：删除链表的倒数第N个结点
描述：
    给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。

示例：
    输入：head = [1,2,3,4,5], n = 2
    输出：[1,2,3,5]

    输入：head = [1], n = 1
    输出：[]

    输入：head = [1,2], n = 1
    输出：[1]

解题思路：
    方法一：两次遍历
        第一次遍历：获取链表长度 length
        第二次遍历：找到要删除节点的前驱节点（第 length - n 个节点）

    方法二：双指针 - O(n) 【推荐】
        使用快慢指针，快指针先走 n 步
        然后快慢指针同时走，当快指针到达末尾时，慢指针指向要删除节点的前驱节点
        使用哑节点（dummy node）简化边界情况处理

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head, n):
        """
        删除链表的倒数第 n 个结点

        Args:
            head: ListNode - 链表头节点
            n: int - 倒数第 n 个

        Returns:
            ListNode - 删除后的链表头节点
        """
        # 创建哑节点，处理删除头节点的情况
        dummy = ListNode(0)
        dummy.next = head

        # 快指针和慢指针
        fast = dummy
        slow = dummy

        # 快指针先走 n+1 步
        # 为什么是 n+1？因为我们要找到要删除节点的前驱节点
        for _ in range(n + 1):
            fast = fast.next

        # 快慢指针同时走，直到快指针到达末尾
        while fast:
            fast = fast.next
            slow = slow.next

        # 此时 slow 指向要删除节点的前驱节点
        # 删除节点
        slow.next = slow.next.next

        return dummy.next


# = ============ 辅助函数 = ============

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


# = ============ 测试代码 = ============

def test_remove_nth_from_end():
    """测试删除链表的倒数第N个结点函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1], 1, []),
        ([1, 2], 1, [1]),
        ([1, 2, 3, 4], 4, [2, 3, 4]),
        ([1, 2, 3], 1, [1, 2]),
    ]

    for i, (arr, n, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.removeNthFromEnd(head, n)
        print(f"测试{i + 1}: list = {arr}, n = {n}")
        print(f"  结果: {linked_list_to_list(result)}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_remove_nth_from_end()
