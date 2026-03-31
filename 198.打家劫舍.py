"""
LeetCode Hot 100 - 第198题
题目：打家劫舍
描述：
    你是一个专业的小偷，计划偷窃沿街的房屋。
    每间房内都藏有一定的现金，影响你偷窃的唯一制约因素就是相邻的房屋装有相互连通的防盗系统。
    如果两间相邻的房屋在同一晚上被小偷闯入，系统会自动报警。
    给定一个代表每个房屋存放金额的非负整数数组，计算你今晚不触动警报装置的情况下能偷窃到的最高金额。

示例：
    输入：[1,2,3,1]
    输出：4
    解释：偷窃第 1 号房屋（金额 = 1），然后偷窃第 3 号房屋（金额 = 3）。
         偷窃到的最高金额 = 1 + 3 = 4。

    输入：[2,7,9,3,1]
    输出：12
    解释：偷窃第 1 号房屋（金额 = 2），偷窃第 3 号房屋（金额 = 9），然后偷窃第 5 号房屋（金额 = 1）。
         偷窃到的最高金额 = 2 + 9 + 1 = 12。

解题思路：
    方法一：动态规划 - O(n)
        dp[i] 表示偷窃到第 i 个房屋时的最高金额
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])
        解释：要么不偷第 i 个房屋（继承 dp[i-1]），要么偷第 i 个房屋（dp[i-2] + nums[i]）

    方法二：优化空间 - O(n)
        只需要记录前两个值

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def rob(self, nums):
        """
        打家劫舍（动态规划优化空间）

        Args:
            nums: List[int] - 房屋金额数组

        Returns:
            int - 能偷窃到的最高金额
        """
        if not nums:
            return 0
        if len(nums) <= 2:
            return max(nums)

        # dp[i-2]
        prev2 = nums[0]
        # dp[i-1]
        prev1 = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            # dp[i] = max(dp[i-1], dp[i-2] + nums[i])
            current = max(prev1, prev2 + nums[i])
            prev2 = prev1
            prev1 = current

        return prev1


# = ============ 测试代码 = ============

def test_rob():
    """测试打家劫舍函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([1], 1),
        ([1, 2], 2),
        ([2, 1, 1, 2], 4),
        ([1, 3, 1, 3, 100], 103),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.rob(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_rob()
