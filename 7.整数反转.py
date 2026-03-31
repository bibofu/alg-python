"""
LeetCode Hot 100 - 第7题
题目：整数反转
描述：
    给你一个 32 位的有符号整数 x，返回将 x 中的数字部分反转后的结果。
    如果反转后整数超过 32 位的有符号整数的范围 [−2^31,  2^31 − 1]，就返回 0。
    假设环境不允许存储 64 位整数（有符号或无符号）。

示例：
    输入：x = 123
    输出：321

    输入：x = -123
    输出：-321

    输入：x = 120
    输出：21

解题思路：
    方法：逐位反转 - O(log|x|)
        每次取最后一位数字，构建反转后的数字
        同时检查是否溢出

时间复杂度：O(log|x|)
空间复杂度：O(1)
"""


class Solution:
    def reverse(self, x):
        """
        整数反转

        Args:
            x: int - 整数

        Returns:
            int - 反转后的整数
        """
        INT_MIN, INT_MAX = -2**31, 2**31 - 1

        result = 0
        sign = 1 if x >= 0 else -1
        x = abs(x)

        while x > 0:
            # 取最后一位
            digit = x % 10
            x = x // 10

            # 检查是否溢出
            if result > (INT_MAX - digit) // 10:
                return 0

            result = result * 10 + digit

        return sign * result


# ============ 测试代码 ============

def test_reverse():
    """测试整数反转函数"""
    solution = Solution()

    test_cases = [
        (123, 321),
        (-123, -321),
        (120, 21),
        (0, 0),
        (1534236469, 0),  # 溢出情况
        (-2147483648, 0),  # 溢出情况
    ]

    for i, (x, expected) in enumerate(test_cases):
        result = solution.reverse(x)
        print(f"测试{i + 1}: x = {x}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_reverse()
