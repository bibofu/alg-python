"""
LeetCode Hot 100 - 第201题
题目：数字范围按位与
描述：
    给你两个整数 left 和 right，返回 [left, right] 范围内所有数字的按位与。

示例：
    输入：left = 5, right = 7
    输出：4

    输入：left = 0, right = 1
    输出：0

解题思路：
    方法：累加求与 - O(right - left)
        初始化 result = right
        从 left + 1 到 right，每个数都累加到 result
        最终 result 就是范围内的所有数字的按位与

时间复杂度：O(right - left)
空间复杂度：O(1)
"""


class Solution:
    def rangeBitwiseAnd(self, left, right):
        """
        数字范围按位与

        Args:
            left: int - 左边界
            right: int - 右边界

        Returns:
            int - 范围内所有数字的按位与
        """
        result = right

        while left < right:
            # left + 1 到 right 之间的数，最终都会变成 0
            right &= right - 1
            # result 也会受到影响
            result &= right

        return result


# ============ 测试代码 ============

def test_range_bitwise_and():
    """测试数字范围按位与函数"""
    solution = Solution()

    test_cases = [
        (5, 7, 4),
        (0, 1, 0),
        (1, 1, 1),
        (6, 7, 6),
        (10, 11, 10),
        (3, 5, 0),
    ]

    for i, (left, right, expected) in enumerate(test_cases):
        result = solution.rangeBitwiseAnd(left, right)
        print(f"测试{i + 1}: left = {left}, right = {right}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_range_bitwise_and()
