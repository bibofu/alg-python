"""
LeetCode Hot 100 - 第416题
题目：分割等和子集
描述：
    给你一个只包含正整数的非空数组 nums。
    请你判断是否可以将这个数组分割成两个子集，使得两个子集的元素和相等。

示例：
    输入：nums = [1,5,11,5]
    输出：true
    解释：数组可以分割成 [1, 5, 5] 和 [11]

    输入：nums = [1,2,3,5]
    输出：false
    解释：数组不能分割成两个元素和相等的子集

解题思路：
    方法：动态规划（0-1 背包）- O(n * sum/2)
        如果数组总和为奇数，返回 False
        目标是找到和为 sum/2 的子集
        dp[i] 表示是否可以组成和为 i 的子集
        dp[i] = dp[i] or dp[i - num]

时间复杂度：O(n * sum/2)
空间复杂度：O(sum/2)
"""


class Solution:
    def canPartition(self, nums):
        """
        分割等和子集（动态规划）

        Args:
            nums: List[int] - 整数数组

        Returns:
            bool - 是否可以分割成两个等和子集
        """
        total = sum(nums)

        # 如果总和为奇数，无法分割成两个等和子集
        if total % 2 != 0:
            return False

        target = total // 2

        # dp[i] 表示是否可以组成和为 i 的子集
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            # 从后往前遍历，避免重复使用
            for i in range(target, num - 1, -1):
                dp[i] = dp[i] or dp[i - num]

        return dp[target]


# ============ 测试代码 ============

def test_can_partition():
    """
    测试分割等和子集函数
    """
    solution = Solution()

    test_cases = [
        ([1, 5, 11, 5], True),
        ([1, 2, 3, 5], False),
        ([1, 1], True),
        ([1, 2, 5], False),
        ([2, 2, 3, 5], False),
        ([2, 2, 2, 2], True),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.canPartition(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_can_partition()
