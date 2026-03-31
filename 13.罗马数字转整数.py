"""
LeetCode Hot 100 - 第13题
题目：罗马数字转整数
描述：
    罗马数字包含以下七种字符：I，V，X，L，C，D 和 M。
    给定一个罗马数字，将其转换为整数。

示例：
    输入：s = "III"
    输出：3

    输入：s = "IV"
    输出：4

    输入：s = "LVIII"
    输出：58

解题思路：
    方法：从左到右扫描 - O(n)
        如果当前字符表示的值小于下一个字符，则减去当前值
        否则加上当前值

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def romanToInt(self, s):
        """
        罗马数字转整数

        Args:
            s: str - 罗马数字

        Returns:
            int - 整数
        """
        # 罗马数字映射
        roman_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        result = 0

        for i in range(len(s)):
            # 如果当前字符表示的值小于下一个字符，则减去当前值
            if i + 1 < len(s) and roman_map[s[i]] < roman_map[s[i + 1]]:
                result -= roman_map[s[i]]
            else:
                result += roman_map[s[i]]

        return result


# ============ 测试代码 ============

def test_roman_to_int():
    """测试罗马数字转整数函数"""
    solution = Solution()

    test_cases = [
        ("III", 3),
        ("IV", 4),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
        ("I", 1),
        ("MMMCMXCIX", 3999),
    ]

    for i, (s, expected) in enumerate(test_cases):
        result = solution.romanToInt(s)
        print(f"测试{i + 1}: s = '{s}'")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_roman_to_int()
