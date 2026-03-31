"""
LeetCode Hot 100 - 第152题
题目：乘积最大子数组
描述：
    给你一个整数数组 nums，请你找出数组中乘积最大的非空连续子数组
    （该子数组中至少包含一个数字），并返回该子数组所对应的乘积。

    注意：本题与「最大子数组和」问题不同，因为负数乘以负数会得到正数。

示例：
    输入：nums = [2,3,-2,4]
    输出：6
    解释：子数组 [2,3] 有最大乘积 6。

    输入：nums = [-2,0,-1]
    输出：0
    解释：结果不能为 2，因为 [-2,-1] 不是子数组。

    输入：nums = [-2,3,-4]
    输出：24
    解释：子数组 [-2,3,-4] 有最大乘积 24。

解题思路：
    方法一：暴力枚举 - O(n^2)
        双重循环，枚举所有可能的子数组

    方法二：动态规划 - O(n) 【推荐】
        维护两个 dp 数组：
        - max_dp[i]：以 nums[i] 结尾的最大乘积
        - min_dp[i]：以 nums[i] 结尾的最小乘积（因为负数可能反转大小关系）

        状态转移：
        - 当 nums[i] > 0 时：
            max_dp[i] = max(nums[i], max_dp[i-1] * nums[i])
            min_dp[i] = min(nums[i], min_dp[i-1] * nums[i])
        - 当 nums < 0 时：
            max_dp[i] = max(nums[i], min_dp[i-1] * nums[i])
            min_dp[i] = min(nums[i], max_dp[i-1] * nums[i])

时间复杂度：O(n)
空间复杂度：O(1) - 可以用变量代替数组
"""


class Solution:
    def maxProduct(self, nums):
        """
        乘积最大子数组（动态规划）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 最大的乘积
        """
        if not nums:
            return 0

        # 初始化最大乘积和最小乘积（因为负数可能反转大小关系）
        max_product = nums[0]
        min_product = nums[0]

        # 全局最大乘积
        result = nums[0]

        for i in range(1, len(nums)):
            # 如果当前数是负数，交换最大和最小乘积
            if nums[i] < 0:
                max_product, min_product = min_product, max_product

            # 更新最大乘积和最小乘积
            max_product = max(nums[i], max_product * nums[i])
            min_product = min(nums[i], min_product * nums[i])

            # 更新全局最大乘积
            result = max(result, max_product)

        return result


# = ============ 测试代码 = ============

def test_max_product():
    """测试乘积最大子数组函数"""
    solution = Solution()

    test_cases = [
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
        ([-2, 3, -4], 24),
        ([0, 2], 2),
        ([-1, -3, -10, 0, 60], 60),
        ([-2, -3, 0, -2, -40], 80),
        ([1, -2, -3, 4], 24),
        ([2, -5, -2, -4, 3], 24),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.maxProduct(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_product()
