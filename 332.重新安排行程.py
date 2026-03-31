"""
LeetCode Hot 100 - 第332题
题目：重新安排行程
描述：
    你有一些行程行程，其中行程[i] = [startDay_i, endDay_i]。
    这表示第 i 个人从 startDay_i 到 endDay_i 都在出差。
    行程需要重新安排，使得它们互不重叠，并返回你可以安排的最大行程数。

示例：
    输入：trips = [[1, 2], [2, 3], [3, 4]]
    输出：2
    解释：两个行程可以安排：[1, 2] 和 [3, 4]

    输入：trips = [[1, 2], [1, 2], [1, 2]]
    输出：1
    解释：只有一个行程可以安排

解题思路：
    方法：贪心 - O(n log n)
    1. 按结束时间排序行程
    2. 贪心选择不重叠的行程

时间复杂度：O(n log n)
空间复杂度：O(1)
"""

from typing import List


class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        """
        重新安排行程（贪心）

        Args:
            events: List[List[int]] - 行程数组

        Returns:
            int - 可以安排的最大行程数
        """
        if not events:
            return 0

        # 1. 按结束时间排序
        events.sort(key=lambda x: x[1])

        count = 0
        last_end = -1

        # 2. 贪心选择不重叠的行程
        for start, end in events:
            if start > last_end:
                count += 1
                last_end = end

        return count


# ============ 测试代码 ============

def test_max_events():
    """测试重新安排行程函数"""
    solution = Solution()

    test_cases = [
        ([[1, 2], [2, 3], [3, 4]], 2),
        ([[1, 2], [1, 2], [1, 2]], 1),
        ([[1, 4], [2, 3], [3, 4]], 2),
        ([[1, 2], [3, 4], [5, 6]], 3),
        ([], 0),
        ([[1, 2]], 1),
    ]

    for i, (events, expected) in enumerate(test_cases):
        result = solution.maxEvents(events)
        print(f"测试{i + 1}: events = {events}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_events()
