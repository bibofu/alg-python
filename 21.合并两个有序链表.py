"""
LeetCode Hot 100 - 第21题
题目：合并两个有序链表
描述：
    将两个升序链表合并为一个新的升序链表并返回。
    新链表是通过拼接给定的两个链表的所有节点组成的。

示例：
    输入：l1 = [1,2,4], l2 = [1,3,4]
    输出：[1,1,2,3,4,4]

    输入：l1 = [], l2 = []
    输出：[]

    输入：l1 = [], l2 = [0]
    输出：[0]

解题思路：
    方法一：迭代 - O(m+n)
        创建哑节点（dummy node）
        比较两个链表的当前节点，将较小的节点链接到结果链表
        依次移动指针，直到一个链表为空
        将剩余的链表链接到结果链表的末尾

    方法二：：递归 - O(m+n)
        比较两个链表的头节点，将较小的节点作为结果头节点
        递归处理剩余部分

时间复杂度：O(m+n) - m 和 n 分别是两个链表的长度
空间复杂度：O(1) - 迭代法；O(m+n) - 递归法（递归栈）
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, l1, l2):
        """
        合并两个有序链表（迭代法）

        Args:
            l1: ListNode - 第一个链表
            l2: ListNode - 第二个链表

        Returns:
            ListNode - 合并后的链表
        """
        # 创建哑节点
        dummy = ListNode(0)
        current = dummy

        # 遍历两个链表，选择较小的节点
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next

        # 链接剩余的节点
        current.next = l1 if l1 else l2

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

def test_merge_two_lists():
    """测试合并两个有序链表函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
        ([1], [1], [1, 1]),
    ]

    for i, (arr1, arr2, expected) in enumerate(test_cases):
        l1 = create_linked_list(arr1)
        l2 = create_linked_list(arr2)
        result = solution.mergeTwoLists(l1, l2)
        print(f"测试{i + 1}: {arr1} + {arr2}")
        print(f"  结果: {linked_list_to_list(result)}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_merge_two_lists()
