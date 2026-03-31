"""
LeetCode Hot 100 - 第142题
题目：环形链表 II
描述：
    给定一个链表的头节点 head，返回链表开始入环的第一个节点。
    如果链表无环，则返回 null。
    不允许修改给定的链表。

示例：
    输入：head = [3,2,0,-4], pos = 1
    输出：返回索引为 1 的节点链表，其环的尾部连接到第二个节点

解题思路：
    方法：哈希表 - O(n)
        使用集合记录访问过的节点
        如果再次遇到某个节点，说明该节点是环的入口

时间复杂度：O(n)
空间复杂度：O(n)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def detectCycle(self, head):
        """
        环形链表 II（哈希表）

        Args:
            head: ListNode - 链表头节点

        Returns:
            ListNode - 环的入口节点，无环返回 None
        """
        if not head or not head.next:
            return None

        visited = set()
        current = head

        while current:
            # 如果当前节点已经访问过，说明是环的入口
            if current in visited:
                return current
            visited.add(current)
            current = current.next

        return None


# ============ 辅助函数 ============

def create_linked_list_with_cycle(arr, pos):
    """
    创建带环的链表

    Args:
        arr: List[int] - 数组
        pos: int - 环的连接位置（下标），-1 表示无环

    Returns:
        ListNode - 链表头节点
    """
    if not arr:
        return None

    nodes = [ListNode(val) for val in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos >= 0:
        nodes[-1].next = nodes[pos]

    return nodes[0]


# ============ 测试代码 ============

def test_detect_cycle():
    """
    测试环形链表 II 函数
    """
    solution = Solution()

    test_cases = [
        ([3, 2, 0, -4], 1, 2),
        ([1, 2], -1, None),
        ([1], -1, None),
    ]

    for i, (arr, pos, expected) in enumerate(test_cases):
        head = create_linked_list_with_cycle(arr, pos)
        result = solution.detectCycle(head)
        expected_val = expected if not expected else expected.val if expected else None
        result_val = result.val if result else None
        print(f"测试{i + 1}: arr = {arr}, pos = {pos}")
        print(f"  期望: {expected_val}, 结果: {result_val}")
        print(f"  {'✓ 通过' if result_val == expected_val else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_detect_cycle()
