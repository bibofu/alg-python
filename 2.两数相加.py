"""
LeetCode Hot 100 - 第2题
题目：两数相加
描述：
    给你两个非空 的链表来代表两个非负整数。数字最高位位于链表开始位置。
    它们的每个节点只存储一位数字。将这两数相加会返回一个新的链表。
    你可以假设除了数字 0 之外，这两个数字都不会以零开头。

示例：
    输入：l1 = [2,4,3], l2 = [5,6,4]
    输出：[7,7,8]
    解释：342 + 465 = 807

    输入：l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
    输出：[8,9,9,9,0,0,0,1]

解题思路：
    1. 使用哑节点（dummy node）简化头节点处理
    2. 同时遍历两个链表，逐位相加
    3. 处理进位 carry
    4. 处理两个链表长度不等的情况
    5. 处理最后可能还有进位的情况

时间复杂度：O(max(m, n)) - m 和 n 分别是两个链表的长度
空间复杂度：O(max(m, n)) - 结果链表的长度
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):
        """
        两数相加（链表形式）

        Args:
            l1: ListNode - 第一个数字的链表表示
            l2: ListNode - 第二个数字的链表表示

        Returns:
            ListNode - 和的链表表示
        """
        # 创建哑节点，简化头节点处理
        dummy = ListNode(0)
        # 当前节点指针
        current = dummy
        # 进位
        carry = 0

        # 当两个链表都没遍历完，或者还有进位时继续
        while l1 or l2 or carry:
            # 获取当前位的值，如果链表已空则为0
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # 计算当前位的和（包括进位）
            total = val1 + val2 + carry

            # 更新进位
            carry = total // 10

            # 当前位的值
            current_digit = total % 10

            # 创建新节点
            current.next = ListNode(current_digit)
            current = current.next

            # 移动到下一个节点
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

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

def test_add_two_numbers():
    """测试两数相加函数"""
    solution = Solution()

    # 测试用例 1
    l1 = create_linked_list([2, 4, 3])
    l2 = create_linked_list([5, 6, 4])
    result = solution.addTwoNumbers(l1, l2)
    print("测试1:")
    print("  输入: [2,4,3] + [5,6,4] = 342 + 465 = 807")
    print(f"  输出: {linked_list_to_list(result)}")
    print()

    # 测试用例 2
    l1 = create_linked_list([9, 9, 9, 9, 9, 9, 9])
    l2 = create_linked_list([9, 9, 9, 9])
    result = solution.addTwoNumbers(l1, l2)
    print("测试2:")
    print("  输入: [9,9,9,9,9,9,9] + [9,9,9,9]")
    print(f"  输出: {linked_list_to_list(result)}")
    print()

    # 测试用例 3: 长度不等
    l1 = create_linked_list([1])
    l2 = create_linked_list([9, 9, 9])
    result = solution.addTwoNumbers(l1, l2)
    print("测试3:")
    print("  输入: [1] + [9,9,9] = 1 + 999 = 1000")
    print(f"  输出: {linked_list_to_list(result)}")
    print()


if __name__ == "__main__":
    test_add_two_numbers()
