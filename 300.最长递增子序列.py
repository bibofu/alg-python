"""
LeetCode Hot 100 - 第300题
题目：最长递增子序列
描述：
    给你一个整数数组 nums，找到其中最长严格递增子序列的长度。
    子序列是由数组派生而来的序列，删除（或不删除）数组中的元素而不改变其余元素的顺序。
    例如，[3,6,2,7] 是数组 [0,3,1,6,2,2,7] 的子序列。

示例：
    输入：nums = [10,9,2,5,3,7,101,18]
    输出：4
    解释：最长递增子序列是 [2,3,7,101]，因此长度为 4。

    输入：nums = [0,1,0,3,2,3]
    输出：4

    输入：nums = [7,7,7,7,7,7,7]
    输出：1

解题思路：
    方法一：动态规划 - O(n^2)
        dp[i] 表示以 nums[i] 结尾的最长递增子序列的长度
        dp[i] = max(dp[j] + 1) for all j < i and nums[j] < nums[i]

    方法二：二分查找 + 动态规划 - O(n log n)
        维护一个数组 tails，tails[i] 表示长度为 i+1 的递增子序列的最小末尾元素
        对于每个元素，使用二分查找找到它应该在 tails 中的位置

时间复杂度：O(n^2) - DP法；O(n log n) - 二分查找法
空间复杂度：O(n)
"""


class Solution:
    def lengthOfLIS(self, nums):
        """
        最长递增子序列（动态规划）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 最长递增子序列的长度
        """
        if not nums:
            return 0

        n = len(nums)
        # dp[i] 表示以 nums[i] 结尾的最长递增子序列的长度
        dp = [1] * n

        for i in range(1, n):
            for j in range(i):
                # 如果 nums[j] < nums[i]，可以接在 dp[j] 后面
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)


# = ============ 测试代码 = ============

def test_length_of_lis():
    """
    测试最长递增子序列函数
    """
    solution = Solution()

    test_cases = [
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7, 7, 7], 1),
        ([1, 2, 3, 4, 5], 5),
        ([5, 4, 3, 2, 1], 1),
        ([], 0),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.lengthOfLIS(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_length_of_lis()
