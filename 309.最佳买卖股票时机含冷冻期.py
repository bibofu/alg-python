"""
LeetCode Hot 100 - 第309题
题目：最佳买卖股票时机含冷冻期
描述：
    给定一个整数数组prices，其中第  prices[i] 表示第 i 天的股票价格 。
    设计一个算法计算出最大利润。在满足以下约束条件下，你可以尽可能地完成更多的交易：
        1. 卖出股票后，你无法在第二天买入股票 (即冷冻期为 1 天)。
        2. 注意：你不能同时参与多笔交易（你必须在再次购买前出售掉之前的股票）。

示例：
    输入：prices = [1,2,3,0,2]
    输出：3
    解释：对应的交易状态为: [买入, 卖出, 冷冻期, 买入, 卖出]
         第 1 天买入，第 2 天卖出，利润为 1
         第 4 天买入，第 5 天卖出，利润为 2
         总利润为 3

    输入：prices = [1]
    输出：0

解题思路：
    方法：动态规划 - O(n)
        定义三种状态：
        1. hold[i]：第 i 天持有股票时的最大利润
        2. sold[i]：第 i 天卖出股票时的最大利润
        3. rest[i]：第 i 天不持有股票且不卖出（即处于冷冻期或之前就没买）时的最大利润

        状态转移：
        hold[i] = max(hold[i-1], rest[i-1] - prices[i])
        sold[i] = hold[i-1] + prices[i]
        rest[i] = max(rest[i-1], sold[i-1])

时间复杂度：O(n)
空间复杂度：O(1) - 可以用变量代替数组
"""


class Solution:
    def maxProfit(self, prices):
        """
        最佳买卖股票时机含冷冻期（动态规划）

        Args:
            prices: List[int] - 股票价格数组

        Returns:
            int - 最大利润
        """
        if not prices:
            return 0

        n = len(prices)

        # 初始化三种状态
        # hold：持有股票
        hold = -prices[0]  # 第0天买入
        # sold：卖出股票
        sold = 0  # 第0天不可能卖出
        # rest：不持有且不卖出
        rest = 0  # 第0天不操作

        for i in range(1, n):
            # 第 i 天持有股票：要么之前就持有，要么今天买入（今天买入需要前一天是 rest 状态）
            new_hold = max(hold, rest - prices[i])
            # 第 i 天卖出：今天卖出，那么前一天必须持有
            new_sold = hold + prices[i]
            # 第 i 天 rest：要么之前就是 rest，要么昨天卖出今天处于冷冻期
            new_rest = max(rest, sold)

            hold, sold, rest = new_hold, new_sold, new_rest

        # 最后一天不能持有股票
        return max(sold, rest)


# = ============ 测试代码 = ============

def test_max_profit():
    """
    测试最佳买卖股票时机含冷冻期函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 0, 2], 3),
        ([1], 0),
        ([1, 2, 3, 4, 5], 4),
        ([5, 4, 3, 2, 1], 0),
        ([1, 2, 4], 3),
        ([1, 2, 1, 2, 1, 2], 3),
    ]

    for i, (prices, expected) in enumerate(test_cases):
        result = solution.maxProfit(prices)
        print(f"测试{i + 1}: prices = {prices}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_profit()
