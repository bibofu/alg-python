"""
LeetCode Hot 100 - 第12题
题目：整数转罗马数字
描述：
    罗马数字包含以下七种字符：I，V，X，L，C，D 和 M。
    给定一个整数，将其转换为罗马数字。

示例：
    输入：num = 3
    输出："III"

    输入：num = 4
    输出："IV"

    输入：num = 58
    输出："LVIII"

解题思路：
    方法：贪心 - O(1)
        按照从大到小的顺序处理罗马数字

时间复杂度：O(1) - 因为数字有限
空间复杂度：O(1)
"""


class Solution:
    def intToRoman(self, num):
        """
        整数转罗马数字

        Args:
            num: int - 整数

        Returns:
            str - 罗马数字
        """
        # 罗马数字映射（从大到小）
        roman_map = [
            (1000, 'M'),
            (900, 'CM'),
            (500, 'D'),
            (400, 'CD'),
            (100, 'C'),
            (90, 'XC'),
            (50, 'L'),
            (40, 'XL'),
            (10, 'X'),
            (9, 'IX'),
            (5, 'V'),
            (4, 'IV'),
            (1, 'I')
        ]

        result = []

        for value, symbol in roman_map:
            # 尽可能多地使用当前符号
            while num >= value:
                result.append(symbol)
                num -= value

        return ''.join(result)


# ============ 测试代码 ============

def test_int_to_roman():
    """测试整数转罗马数字函数"""
    solution = Solution()

    test_cases = [
        (3, "III"),
        (4, "IV"),
        (58, "LVIII"),
        (1994, "MCMXCIV"),
        (1, "I"),
        (3999, "MMMCMXCIX"),
    ]

    for i, (num, expected) in enumerate(test_cases):
        result = solution.intToRoman(num)
        print(f"测试{i + 1}: num = {num}")
        print(f"  期望: '{expected}', 结果: '{result}'")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_int_to_roman()
