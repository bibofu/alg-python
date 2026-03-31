"""
LeetCode Hot 100 - 第215题
题目：数组中的第K个最大元素
描述：
    给定整数数组 nums 和整数 k，请返回数组中第 k 个最大的元素。
    注意：你需要找的是数组排序后的第 k 个最大的元素，而不是第 k 个不同的元素。

示例：
    输入：[3,2,1,5,6,4] 和 k = 2
    输出：5

    输入：[3,2,3,1,2,4,5,5,6] 和 k = 4
    输出：4

解题思路：
    方法一：排序 - O(n log n)
        排序后返回第 k 个最大的元素

    方法二：堆（优先队列）- O(n log k)
        使用大小为 k 的最小堆
        遍历数组，将元素加入堆
        如果堆大小超过 k，弹出堆顶（最小的）
        最终堆顶就是第 k 个最大的元素

    方法三：快速选择 - O(n) 平均
        类似于快速排序，但只递归一边

时间复杂度：O(n log k) - 堆方法；O(n) 平均 - 快速选择
空间复杂度：O(k) - 堆方法；O(1) - 快速选择
"""

import heapq


class Solution:
    def findKthLargest(self, nums, k):
        """
        数组中的第 K 个最大元素（最小堆）

        Args:
            nums: List[int] - 整数数组
            k: int - 第 k 个最大

        Returns:
            int - 第 k 个最大的元素
        """
        # 使用最小堆，维护大小为 k
        heap = []

        for num in nums:
            # 将元素加入堆
            heapq.heappush(heap, num)
            # 如果堆大小超过 k，弹出堆顶（最小的）
            if len(heap) > k:
                heapq.heappop(heap)

        # 堆顶就是第 k 个最大的元素
        return heap[0]


# = ============ 测试代码 = ============

def test_find_kth_largest():
    """
    测试数组中的第 K 个最大元素函数
    """
    solution = Solution()

    test_cases = [
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
        ([1], 1, 1),
        ([1, 2, 3, 4, 5], 5, 1),
        ([1, 2, 3, 4, 5], 1, 5),
    ]

    for i, (nums, k, expected) in enumerate(test_cases):
        result = solution.findKthLargest(nums, k)
        print(f"测试{i + 1}: nums = {nums}, k = {k}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_find_kth_largest()
