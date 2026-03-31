"""
LeetCode Hot 100 - 第25题
题目：K个一组翻转链表
描述：
    给你一个链表，每 k 个节点一组进行翻转，请你返回翻转后的链表。
    k 是一个正整数，它的值小于或等于链表的长度。
    如果节点总数不是 k 的整数倍，那么请将最后剩余的节点保持原有顺序。

示例：
    输入：head = [1,2,3,4,5], k = 2
    输出：[2,1,4,3,5]

    输入：head = [1,2,3,4,5], k = 3
    输出：[3,2,1,4,5]

    输入：head = [1,2,3,4,5], k = 1
    输出：[1,2,3,4,5]

解题思路：
    方法：迭代 - O(n)
        使用哑节点（dummy node）简化头节点处理
        每次处理 k 个节点，翻转后连接到结果链表

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None) -> None:
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: int, k: int):
        """
        K 个一组翻转链表

        Args:
            head: ListNode - 链表头节点
            k: int - 每组翻转的节点数

        Returns:
            ListNode - 翻转后的链表头节点
        """
        # 创建哑节点
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while prev.next:
            # 检查剩余节点数是否足够 k 个
            tail = prev.next
            count = 0
            while count < k and tail:
                tail = tail.next
                count += 1

            # 如果剩余节点数不足 k 个，返回
            if count < k:
                break

            # 翻转 k 个节点
            current = prev.next
            next_head = None
            for _ in range(k):
                next_node = current.next
                current.next = next_head
                next_head = current
                current = next_node

            # 连接翻转后的子链表
            prev.next.next = current
            temp = prev.next
            prev.next = next_head
            prev = temp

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

def test_reverse_k_group():
    """测试 K 个一组翻转链表函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
        ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
        ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 5, [5, 4, 3, 2, 1]),
        ([1], 1, [1]),
    ]

    for i, (arr, k, expected) in enumerate(test_cases):
        head = create_linked_list(arr)
        result = solution.reverseKGroup(head, k)
        print(f"测试{i + 1}: arr = {arr}, k = {k}")
        print(f"  结果: {linked_list_to_list(result)}, 期望: {expected}")
        print(f"  {'✓ 通过' if linked_list_to_list(result) == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_reverse_k_group()
