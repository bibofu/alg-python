"""
LeetCode Hot 100 - 第141题
题目：环形链表
描述：
    给你一个链表的头节点 head，判断链表中是否有环。
    如果链表中有某个节点，可以通过连续跟踪 next 指针再次到达，则存在环。
    如果链表中存在环，则返回 true。否则，返回 false。

示例：
    输入：head = [3,2,0,-4], pos = 1
    输出：true
    解释：链表中有一个环，其尾部连接到第二个节点。

    输入：head = [1,2], pos = -1
    输出：false
    解释：链表中没有环。

解题思路：
    方法一：哈希表 - O(n)
        使用集合记录访问过的节点

    方法二：快慢指针 - O(n) 【推荐】
        使用快慢指针，如果存在环，快指针最终会追上慢指针
        如果不存在环，快指针会先到达链表末尾

时间复杂度：O(n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head):
        """
        环形链表（快慢指针）

        Args:
            head: ListNode - 链表头节点

        Returns:
            bool - 是否有环
        """
        if not head or not head.next:
            return False

        slow = head
        fast = head.next

        # 快慢指针，快指针每次走两步，慢指针每次走一步
        while fast and fast.next:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next.next

        return False


# = ============ 辅助函数 = ============

def create_linked_list_with_cycle(arr, pos):
    """
    创建带环的链表

    Args:
        arr: List[int] - 数组
        pos: int - 环的连接位置（下标），-1 表示无环

    Returns:
        ListNode - 链头头节点
    """
    if not arr:
        return None

    nodes = [ListNode(val) for val in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos >= 0:
        nodes[-1].next = nodes[pos]

    return nodes[0]


# = ============ 测试代码 = ============

def test_has_cycle():
    """
    测试环形链表函数
    """
    solution = Solution()

    test_cases = [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], -1, False),
        ([1], -1, False),
        ([1, 2, 3, 4], 0, True),
    ]

    for i, (arr, pos, expected) in enumerate(test_cases):
        head = create_linked_list_with_cycle(arr, pos)
        result = solution.hasCycle(head)
        print(f"测试{i + 1}: arr = {arr}, pos = {pos}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_has_cycle()
