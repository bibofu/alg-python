"""
LeetCode Hot 100 - 第53题
题目：最大子数组和
描述：
    给你一个整数数组 nums，请你找出一个具有最大和的连续子数组
    （子数组最少包含一个元素），返回其最大和。
    子数组是数组中的一个连续部分。

示例：
    输入：nums = [-2,1,-3,4,-1,2,1,-5,4]
    输出：6
    解释：连续子数组 [4,-1,2,1] 的和最大，为 6。

    输入：nums = [1]
    输出：1

    输入：nums = [5,4,-1,7,8]
    输出：23

解题思路：
    方法一：暴力枚举 - O(n^2)
        双重循环，枚举所有可能的子数组

    方法二：动态规划 - O(n) 【推荐】
        dp[i] 表示以 nums[i] 结尾的最大子数组和
        dp[i] = max(nums[i], dp[i-1] + nums[i])
        解释：要么开始新的子数组，要么继续之前的子数组

    方法三：Kadane 算法（贪心）- O(n)
        维护当前子数组和 current_sum 和最大和 max_sum
        当 current_sum 小于 0 时，重置为 0（因为负数只会让后面的和更小）

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def maxSubArray(self, nums):
        """
        最大子数组和（Kadane算法）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 最大子数组和
        """
        if not nums:
            return 0

        # 初始化最大和为第一个元素
        max_sum = nums[0]
        # 当前子数组和
        current_sum = nums[0]

        # 从第二个元素开始遍历
        for i in range(1, len(nums)):
            # 选择：开始新的子数组 还是 继续之前的子数组
            current_sum = max(nums[i], current_sum + nums[i])
            # 更新最大和
            max_sum = max(max_sum, current_sum)

        return max_sum


# = ============ 测试代码 = ============

def test_max_sub_array():
    """测试最大子数组和函数"""
    solution = Solution()

    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-1, -2, -3, -4], -1),
        ([1, -2, 3, -4, 5, -6, 7], 7),
        ([-2, -3, 4, -1, -2, 1, 5, -3], 7),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.maxSubArray(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_sub_array()
