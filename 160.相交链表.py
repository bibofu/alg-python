"""
LeetCode Hot 100 - 第160题
题目：相交链表
描述：
    给你两个单链表的头节点 headA 和 headB，请你找出并返回两个单链表相交的起始节点。
    如果两个链表没有交点，返回 null。
    题目数据 保证 整个链式结构中不存在环。

示例：
    输入：intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], skipA = 2, skipB = 3
    输出：Intersected at '8'
    解释：相交节点的值为 8

    输入：intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
    输出：Intersected at '2'

解题思路：
    方法一：哈希表 - O(m + n)
        遍历链表 A，将所有节点存入集合
        遍历链表 B，检查节点是否在集合中

    方法二：双指针 - O(m + n) 【推荐】
        使用两个指针分别遍历两个链表
        当一个指针到达链表末尾时，跳到另一个链表的头节点
        两个指针会在相交点相遇（如果没有相交则在 None 相遇）

时间复杂度：O(m + n)
空间复杂度：O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def getIntersectionNode(self, headA, headB):
        """
        相交链表（双指针）

        Args:
            headA: ListNode - 链表 A 的头节点
            headB: ListNode - 链表 B 的头节点

        Returns:
            ListNode - 相交的起始节点，如果没有相交返回 None
        """
        # 双指针
        pA = headA
        pB = headB

        # 当两个指针相等时，要么是相交节点，要么都是 None
        while pA != pB:
            # pA 走完链表 A 后跳到链表 B
            pA = pA.next if pA else headB
            # pB 走完链表 B 后跳到链表 A
            pB = pB.next if pB else headA

        return pA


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


def create_intersected_list(listA, skipA, listB, skipB):
    """
    创建相交链表
    """
    if not listA or not listB:
        return None, None

    # 创建链表 A
    nodesA = [ListNode(val) for val in listA]
    for i in range(len(nodesA) - 1):
        nodesA[i].next = nodesA[i + 1]

    # 创建链表 B
    nodesB = [ListNode(val) for val in listB]
    for i in range(len(nodesB) - 1):
        nodesB[i].next = nodesB[i + 1]

    # 设置相交点
    if skipA < len(nodesA) and skipB < len(nodesB):
        nodesB[-1].next = nodesA[skipA]

    return nodesA[0], nodesB[0]


# = ============ 测试代码 = ============

def test_get_intersection_node():
    """
    测试相交链表函数
    """
    solution = Solution()

    # 测试用例 1
    headA, headB = create_intersected_list([4, 1, 8, 4, 5], 2, [5, 6, 1, 8, 4, 5], 3)
    result = solution.getIntersectionNode(headA, headB)
    print(f"测试1: 相交节点的值 = {result.val if result else None}, 期望: 8")
    print(f"  {'✓ 通过' if result and result.val == 8 else '✗ 失败'}")
    print()

    # 测试用例 2：无相交
    headA, headB = create_linked_list([1, 2, 3]), create_linked_list([4, 5, 6])
    result = solution.getIntersectionNode(headA, headB)
    print(f"测试2: 相交节点 = {result}, 期望: None")
    print(f"  {'✓ 通过' if result is None else '✗ 失败'}")
    print()


if __name__ == "__main__":
    test_get_intersection_node()
