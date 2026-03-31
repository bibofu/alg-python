"""
LeetCode Hot 100 - 第239题
题目：滑动窗口最大值
描述：
    给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。
    你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。
    返回滑动窗口中的最大值。

示例：
    输入：nums = [1,3,-1,-3,5,3,6,7], k = 3
    输出：[3,3,5,5,6,7]
    解释：
        滑动窗口的位置                最大值
        ---------------               -----
        [1  3  -1] -3  5  3  6  7       3
         1 [3  -1  -3] 5  3  6  7       3
         1  3 [-1  -3  5] 3  6  7       5
         1  3  -1 [-3  5  3] 6  7       5
         1  3  -1  -3 [5  3  6] 7       6
         1  3  -1  -3  5 [3  6  7]      7

    输入：nums = [1], k = 1
    输出：[1]

解题思路：
    方法一：暴力 - O(n * k)
        每次遍历滑动窗口找最大值

    方法二：单调队列 - O(n) 【推荐】
        维护一个单调递减的双端队列，存储元素的下标
        队列头部是当前窗口的最大值
        当滑动窗口向右移动时：
        1. 移除队列中不在窗口内的元素
        2. 维护单调递减性质，移除队列尾部小于当前元素的元素
        3. 将当前元素下标加入队列

时间复杂度：O(n)
空间复杂度：O(k)
"""

from collections import deque


class Solution:
    def maxSlidingWindow(self, nums, k):
        """
        滑动窗口最大值（单调队列）

        Args:
            nums: List[int] - 整数数组
            k: int - 滑动窗口大小

        Returns:
            List[int] - 滑动窗口最大值
        """
        if not nums or k == 0:
            return []

        result = []
        # 双端队列，存储元素的下标，队头是当前窗口最大值的下标
        queue = deque()

        for i, num in enumerate(nums):
            # 移除队列中不在当前窗口内的元素
            while queue and queue[0] < i - k + 1:
                queue.popleft()

            # 维护单调递减性质，移除队列尾部小于当前元素的元素
            while queue and nums[queue[-1]] < num:
                queue.pop()

            # 将当前元素下标加入队列
            queue.append(i)

            # 如果已经形成一个完整的滑动窗口，记录最大值
            if i >= k - 1:
                result.append(nums[queue[0]])

        return result


# = ============ 测试代码 = ============

def test_max_sliding_window():
    """
    测试滑动窗口最大值函数
    """
    solution = Solution()

    test_cases = [
        ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
        ([1], 1, [1]),
        ([1, -1], 1, [1, -1]),
        ([9, 11], 2, [11]),
        ([4, -2], 2, [4]),
        ([1, 3, 1, 2, 0, 5], 3, [3, 3, 2, 5]),
    ]

    for i, (nums, k, expected) in enumerate(test_cases):
        result = solution.maxSlidingWindow(nums, k)
        print(f"测试{i + 1}: nums = {nums}, k = {k}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_sliding_window()
