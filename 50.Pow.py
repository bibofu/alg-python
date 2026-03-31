"""
LeetCode Hot 100 - 第50题
题目：Pow(x, n)
描述：
    实现 pow(x, n)，即计算 x 的整数 n 次幂函数（即，x^n）。

示例：
    输入：x = 2.00000, n = 10
    输出：1024.00000

    输入：x = 2.10000, n = 3
    输出：9.26100

    输入：x = 2.00000, n = -2
    输出：0.25000

解题思路：
    方法一：暴力 - O(n)
        逐次相乘

    方法二：快速幂 - O(log n)
        使用分治思想：
        - 当 n 为偶数时，x^n = (x^(n/2))^2
        - 当 n 为奇数时，x^n = x * x^(n-1)
        - 处理 n 为负数的情况

时间复杂度：O(log n)
空间复杂度：O(log n) - 递归栈；O(1) - 迭代
"""


class Solution:
    def myPow(self, x, n):
        """
        Pow(x, n)（快速幂 - 迭代）

        Args:
            x: float - 底数
            n: int - 指数

        Returns:
            float - x^n
        """
        # 处理 n 为负数的情况
        if n < 0:
            x = 1 / x
            n = -n

        result = 1
        current = x

        # 使用位运算实现快速幂
        while n > 0:
            # 如果当前位为 1，将 current 乘入结果
            if n % 2 == 1:
                result *= current
            # current 平方
            current *= current
            # n 右移一位
            n //= 2

        return result


# = ============ 测试代码 = ============

def test_my_pow():
    """
    测试 pow(x, n) 函数
    """
    solution = Solution()

    test_cases = [
        (2.00000, 10, 1024.00000),
        (2.10000, 3, 9.26100),
        (2.00000, -2, 0.25000),
        (1.00000, 2147483647, 1.00000),
        (2.00000, 0, 1.00000),
        (0.00001, 2147483647, 0.0),
    ]

    for i, (x, n, expected) in enumerate(test_cases):
        result = solution.myPow(x, n)
        print(f"测试{i + 1}: x = {x}, n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        # 使用相对误差判断浮点数相等
        if expected == 0:
            passed = abs(result) < 1e-10
        else:
            passed = abs(result - expected) / expected < 1e-5
        print(f"  {'✓ 通过' if passed else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_my_pow()
