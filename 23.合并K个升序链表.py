"""
LeetCode Hot 100 - 第23题
题目：合并K个升序链表
描述：
    给你一个链表数组，每个链表都已经按升序排列。
    请你将所有链表合并到一个升序链表中，返回合并后的链表。

示例：
    输入：lists = [[1,4,5],[1,3,4],[2,6]]
    输出：[1,1,2,3,4,4,5,6]

    输入：lists = []
    输出：[]

    输入：lists = [[]]
    输出：[]

解题思路：
    方法一：逐个合并 - O(k * n)
        每次合并两个链表，合并 k-1 次

    方法二：优先队列（堆）- O(n log k) 【推荐】
        将所有链表的头节点加入最小堆
        每次弹出堆顶元素，将其后继节点加入堆

时间复杂度：O(n log k) - n 是所有节点的总数，k 是链表数量
空间复杂度：O(k) - 堆的空间
"""

import heapq


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __lt__(self, other):
        """定义比较运算符，用于堆排序"""
        return self.val < other.val


class Solution:
    def mergeKLists(self, lists):
        """
        合并 K 个升序链表（优先队列）

        Args:
            lists: List[ListNode] - 链表数组

        Returns:
            ListNode - 合并后的链表头节点
        """
        if not lists:
            return None

        # 创建哑节点
        dummy = ListNode(0)
        current = dummy

        # 最小堆
        heap = []

        # 将所有链表的头节点加入堆
        for node in lists:
            if node:
                heapq.heappush(heap, node)

        # 每次弹出堆顶元素（最小值）
        while heap:
            node = heapq.heappop(heap)
            current.next = node
            current = current.next

            # 如果当前节点有后继节点，加入堆
            if node.next:
                heapq.heappush(heap, node.next)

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

def test_merge_k_lists():
    """测试合并 K 个升序链表函数"""
    solution = Solution()

    # 测试用例 1
    lists = [create_linked_list([1, 4, 5]), create_linked_list([1, 3, 4]), create_linked_list([2, 6])]
    result = solution.mergeKLists(lists)
    print("测试1:")
    print("  输入: [[1,4,5],[1,3,4],[2,6]]")
    print(f"  结果: {linked_list_to_list(result)}")
    print()

    # 测试用例 2：空数组
    lists = []
    result = solution.mergeKLists(lists)
    print("测试2:")
    print("  输入: []")
    print(f"  结果: {linked_list_to_list(result)}")
    print()


if __name__ == "__main__":
    test_merge_k_lists()
