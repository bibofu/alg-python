"""
LeetCode Hot 100 - 第82题
题目：删除排序链表中的重复元素 II
描述：
    给定一个已排序的链表的头 head，删除原始链表中所有重复数字的节点，
    只保留不同的数字。返回已排序的链表。

示例：
    输入：head = [1,2,3,3,4,4,5]
    输出：[1,2,5]

    输入：head = [1,1,1,2,3]
    输出：[2,3]

解题思路：
    方法：遍历 - O(n)
        使用哑节点简化头节点处理
        遍历链表，如果当前节点与下一个节点值相同，
        则删除所有相同值的节点

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head):
        """
        删除排序链表中的重复元素 II

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 删除后的链表头节点
        """
        # 创建哑节点
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while head and head.next:
            # 如果当前节点与下一个节点值相同
            if head.val == head.next.val:
                # 删除所有相同值的节点
                duplicate_value = head.val
                while head and head.val == duplicate_value:
                    head = head.next
                prev.next = head
            else:
                # 移动指针
                prev = head
                head = head.next

        return dummy.next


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

def test_delete_duplicates():
    """测试删除排序链表中的重复元素 II 函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 3, 4, 4, 5], [1, 2, 5]),
        ([1, 1, 1, 2, 3], [2, 3]),
        ([1, 1, 2], [2]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
    ]

    for i, (arr, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.deleteDuplicates(head)
        print(f"测试{i + 1}: arr = {arr}")
        print(f"  期望: {expected}, 结果: {linked_list_to_list(result)}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_delete_duplicates()
