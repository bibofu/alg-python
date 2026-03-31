"""
LeetCode Hot 100 - 第347题
题目：前 K 个高频元素
描述：
    给你一个整数数组 nums 和一个整数 k，请你返回其中出现频率前 k 高的元素。
    你可以按任意顺序返回答案。

示例：
    输入：nums = [1,1,1,2,2,3], k = 2
    输出：[1,2]

    输入：nums = [1], k = 1
    输出：[1]

解题思路：
    方法一：哈希表 + 排序 - O(n log n)
        统计每个元素的频率，然后排序

    方法二：哈希表 + 最小堆 - O(n log k)
        统计每个元素的频率，使用大小为 k 的最小堆

时间复杂度：O(n log k)
空间复杂度：O(n + k)
"""

import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums, k):
        """
        前 K 个高频元素（最小堆）

        Args:
            nums: List[int] - 整数数组
            k: int - 返回前 k 个

        Returns:
            List[int] - 前 k 个高频元素
        """
        # 统计元素频率
        freq = Counter(nums)

        # 使用最小堆，存储 (频率, 元素)
        heap = []
        for num, count in freq.items():
            heapq.heappush(heap, (count, num))
            # 如果堆大小超过 k，弹出堆顶（频率最小的）
            if len(heap) > k:
                heapq.heappop(heap)

        # 返回堆中的元素
        return [num for count, num in heap]


# ============ 测试代码 ============

def test_top_k_frequent():
    """
    测试前 K 个高频元素函数
    """
    solution = Solution()

    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        ([1, 1, 2, 2, 3, 3, 3, 4, 4, 4], 2, {3, 4}),
        ([1, 2, 2, 3, 3, 3], 1, {3}),
    ]

    for i, (nums, k, expected) in enumerate(test_cases):
        result = set(solution.topKFrequent(nums, k))
        print(f"测试{i + 1}: nums = {nums}, k = {k}")
        print(f"  结果: {result}, 期望: {expected}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_top_k_frequent()
