"""
LeetCode Hot 100 - 第70题
题目：爬楼梯
描述：
    假设你正在爬楼梯。需要 n 阶你才能到达楼顶。
    每次你可以爬 1 或 2 个台阶。你有多少种不同的方法可以爬到楼顶呢？

示例：
    输入：n = 2
    输出：2
    解释：有两种方法可以爬到楼顶：
         1. 1 阶 + 1 阶
         2. 2 阶

    输入：n = 3
    输出：3
    解释：有三种方法可以爬到楼顶：
         1. 1 阶 + 1 阶 + 1 阶
         2. 1 阶 + 2 阶
         3. 2 阶 + 1 阶

解题思路：
    方法一：递归 - O(2^n)
        f(n) = f(n-1) + f(n-2)

    方法二：动态规划 - O(n)
        dp[i] 表示爬到第 i 阶的方法数
        dp[i] = dp[i-1] + dp[i-2]

    方法三：斐波那契数列 - O(n)
        只需要记录前两个值

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def climbStairs(self, n):
        """
        爬楼梯（斐波那契数列）

        Args:
            n: int - 楼梯阶数

        Returns:
            int - 爬到楼顶的方法数
        """
        if n <= 2:
            return n

        # 只需要记录前两个值
        prev2 = 1  # dp[i-2]
        prev1 = 2  # dp[i-1]

        for i in range(3, n + 1):
            # dp[i] = dp[i-1] + dp[i-2]
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current

        return prev1


# = ============ 测试代码 = ============

def test_climb_stairs():
    """测试爬楼梯函数"""
    solution = Solution()

    test_cases = [
        (2, 2),
        (3, 3),
        (1, 1),
        (4, 5),
        (5, 8),
        (10, 89),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.climbStairs(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_climb_stairs()
