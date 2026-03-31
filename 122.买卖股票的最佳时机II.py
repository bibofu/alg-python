"""
LeetCode Hot 100 - 第122题
题目：买卖股票的最佳时机 II
描述：
    给你一个整数数组 prices，其中 prices[i] 是某支股票第 i 天的价格。
    在每一天，你可以决定是否购买和/或出售股票。
    你在任何时候最多只能持有一股股票。
    你也可以先购买，然后在同一天出售。返回你能获得的最大利润。

示例：
    输入：prices = [7,1,5,3,6,4]
    输出：7
    解释：在第 2 天（股票价格 = 1）的时候买入，在第 3 天（股票价格 = 5）的时候卖出，
         这笔交易所能获得利润 = 5 - 1 = 4。
         随后，在第 4 天（股票价格 = 3）的时候买入，在第 5 天（股票价格 = 6）的时候卖出，
         这笔交易所能获得利润 = 6 - 3 = 3。
         总利润为 4 + 3 = 7。

    输入：prices = [1,2,3,4,5]
    输出：4
    解释：在第 1 天（股票价格 = 1）的时候买入，在第 5 天 （股票价格 = 5）的时候卖出，
         这笔交易所能获得利润 = 5 - 1 = 4。
         总利润为 4。

    输入：prices = [7,6,4,3,1]
    输出：0
    解释：在这种情况下，没有交易完成，所以最大利润为 0。

解题思路：
    方法：贪心 - O(n)
        只要有利润就进行交易
        即：如果今天的价格比昨天高，就卖出（模拟昨天买入今天卖出）
        将所有正的差值相加

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def maxProfit(self, prices):
        """
        买卖股票的最佳时机 II（贪心）

        Args:
            prices: List[int] - 股票价格数组

        Returns:
            int - 最大利润
        """
        if not prices:
            return 0

        max_profit = 0

        # 遍历，计算相邻两天的差值
        for i in range(1, len(prices)):
            # 如果今天的价格比昨天高，就进行交易
            if prices[i] > prices[i - 1]:
                max_profit += prices[i] - prices[i - 1]

        return max_profit


# = ============ 测试代码 = ============

def test_max_profit():
    """测试买卖股票的最佳时机 II 函数"""
    solution = Solution()

    test_cases = [
        ([7, 1, 5, 3, 6, 4], 7),
        ([1, 2, 3, 4, 5], 4),
        ([7, 6, 4, 3, 1], 0),
        ([1], 0),
        ([1, 1, 1, 1], 0),
        ([1, 2, 1, 2, 1, 2], 2),
    ]

    for i, (prices, expected) in enumerate(test_cases):
        result = solution.maxProfit(prices)
        print(f"测试{i + 1}: prices = {prices}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_profit()
