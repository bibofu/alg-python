"""
LeetCode Hot 100 - 第121题
题目：买卖股票的最佳时机
描述：
    给定一个数组 prices，它的第 i 个元素 prices[i] 是一支给定股票第 i 天的价格。
    如果你最多只允许完成一笔交易（即买入和卖出一支股票一次），
    设计一个算法来计算你所能获取的最大利润。

    注意：你不能在买入股票前卖出股票。

示例：
    输入：[7,1,5,3,6,4]
    输出：5
    解释：在第 2 天（股票价格 = 1）的时候买入，在第 5 天（股票价格 = 6）的时候卖出，
         最大利润 = 6-1 = 5。注意利润不能是 7-1 = 6，因为卖出价格需要大于买入价格，
         同时，你不能在买入前卖出股票。

    输入：[7,6,4,3,1]
    输出：0
    解释：在这种情况下，没有交易完成，所以最大利润为 0。

解题思路：
    方法一：暴力枚举 - O(n^2)
        枚举所有可能的买入和卖出日期

    方法二：一次遍历 - O(n)
        维护最低价格 min_price 和最大利润 max_profit
        对于每一天，计算如果今天卖出能获得的利润

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def maxProfit(self, prices):
        """
        买卖股票的最佳时机（一次遍历）

        Args:
            prices: List[int] - 股票价格数组

        Returns:
            int - 最大利润
        """
        if not prices:
            return 0

        # 维护最低价格
        min_price = prices[0]
        # 维护最大利润
        max_profit = 0

        for price in prices[1:]:
            # 更新最大利润
            max_profit = max(max_profit, price - min_price)
            # 更新最低价格
            min_price = min(min_price, price)

        return max_profit


# = ============ 测试代码 = ============

def test_max_profit():
    """测试买卖股票的最佳时机函数"""
    solution = Solution()

    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2], 1),
        ([2, 1], 0),
        ([1], 0),
        ([2, 4, 1], 2),
        ([3, 3, 5, 0, 0, 3, 1, 4], 4),
    ]

    for i, (prices, expected) in enumerate(test_cases):
        result = solution.maxProfit(prices)
        print(f"测试{i + 1}: prices = {prices}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_profit()
