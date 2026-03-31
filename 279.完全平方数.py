"""
LeetCode Hot 100 - 第279题
题目：完全平方数
描述：
    给你一个整数 n，返回和为 n 的完全平方数的最少数量。
    完全平方数是指 1, 4, 9, 16, ... 这样的数。

示例：
    输入：n = 12
    输出：3
    解释：12 = 4 + 4 + 4

    输入：n = 13
    输出：2
    解释：13 = 4 + 9

解题思路：
    方法一：动态规划 - O(n * sqrt(n))
        dp[i] 表示和为 i 的完全平方数的最少数量
        dp[i] = min(dp[i - j*j] + 1) for all j such that j*j <= i

    方法二：数学（四平方定理）- O(sqrt(n))
        拉格朗日四平方定理：每个正整数都可以表示为最多四个平方数的和

时间复杂度：O(n * sqrt(n))
空间复杂度：O(n)
"""

import math


class Solution:
    def numSquares(self, n):
        """
        完全平方数（动态规划）

        Args:
            n: int - 目标和

        Returns:
            int - 完全平方数的最少数量
        """
        # dp[i] 表示和为 i 的完全平方数的最少数量
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            # 尝试所有可能的完全平方数
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1

        return dp[n]


# ============ 测试代码 ============

def test_num_squares():
    """
    测试完全平方数函数
    """
    solution = Solution()

    test_cases = [
        (12, 3),
        (13, 2),
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 1),
        (5, 2),
        (7, 4),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.numSquares(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_num_squares()
