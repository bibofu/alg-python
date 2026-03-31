"""
LeetCode Hot 100 - 第322题
题目：零钱兑换
描述：
    给你一个整数数组 coins，表示不同面额的硬币；
    另给一个整数 amount，表示总金额。
    计算并返回可以凑成总金额所需的硬币的最少个数。
    如果没有任何一种硬币组合能组成总金额，返回 -1。
    你可以认为每种硬币的数量是无限的。

示例：
    输入：coins = [1, 2, 5], amount = 11
    输出：3
    解释：11 = 5 + 5 + 1

    输入：coins = [2], amount = 3
    输出：-1

    输入：coins = [1], amount = 0
    输出：0

解题思路：
    方法一：暴力递归 - O(S^n) - S 是金额大小
        尝试所有可能的硬币组合

    方法二：动态规划 - O(S * n)
        dp[i] 表示凑成金额 i 所需的最少硬币数
        dp[i] = min(dp[i - coin] + 1) for all coin in coins if coin <= i
        初始化 dp[0] = 0，其他为 +∞

时间复杂度：O(S * n) - S 是金额大小，n 是硬币种类数
空间复杂度：O(S)
"""

import math


class Solution:
    def coinChange(self, coins, amount):
        """
        零钱兑换（动态规划）

        Args:
            coins: List[int] - 硬币面额数组
            amount: int - 总金额

        Returns:
            int - 所需的最少硬币数，如果无法凑成返回 -1
        """
        if amount == 0:
            return 0

        # dp[i] 表示凑成金额 i 所需的最少硬币数
        dp = [math.inf] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != math.inf else -1


# = ============ 测试代码 = ============

def test_coin_change():
    """
    测试零钱兑换函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1, 2, 5], 100, 20),
        ([186, 419, 83, 408], 6249, 20),
    ]

    for i, (coins, amount, expected) in enumerate(test_cases):
        result = solution.coinChange(coins, amount)
        print(f"测试{i + 1}: coins = {coins}, amount = {amount}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_coin_change()
