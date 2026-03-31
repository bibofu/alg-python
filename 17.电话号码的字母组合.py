"""
LeetCode Hot 100 - 第17题
题目：电话号码的字母组合
描述：
    给定一个仅包含数字 2-9 的字符串，返回所有它能表示的字母组合。
    答案可以按任意顺序返回。
    数字到字母的映射（与电话按键相同）：
        2 -> abc
        3 -> def
        4 -> ghi
        5 -> jkl
        6 -> mno
        7 -> pqrs
        8 -> tuv
        9 -> wxyz

示例：
    输入：digits = "23"
    输出：["ad","ae","af","bd","be","bf","cd","ce","cf"]

    输入：digits = ""
    输出：[]

    输入：digits = "2"
    输出：["a","b","c"]

解题思路：
    方法：回溯 - O(3^n * 4^m) - n 是对应 3 个字母的数字个数，m 是对应 4 个字母的数字个数
        逐个处理数字，对于每个数字，尝试所有可能的字母
        使用递归生成所有组合

时间复杂度：O(3^n * 4^m)
空间复杂度：O(n) - 递归栈
"""

from typing import List


class Solution:
    def letterCombinations(self, digits):
        """
        电话号码的字母组合（回溯）

        Args:
            digits: str - 数字字符串

        Returns:
            List[str] - 所有可能的字母组合
        """
        if not digits:
            return []

        # 数字到字母的映射
        phone_map = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        result = []
        self.backtrack(digits, phone_map, 0, '', result)
        return result

    def backtrack(self, digits, phone_map, index, current, result):
        """
        回溯生成所有组合

        Args:
            digits: str - 数字字符串
            phone_map: Dict[str, str] - 数字到字母的映射
            index: int - 当前处理的数字索引
            current: str - 当前组合
            result: List[str] - 结果列表
        """
        # 如果已经处理完所有数字，将当前组合加入结果
        if index == len(digits):
            result.append(current)
            return

        # 获取当前数字对应的所有字母
        digit = digits[index]
        for letter in phone_map[digit]:
            # 选择当前字母，继续递归
            self.backtrack(digits, phone_map, index + 1, current + letter, result)


# = ============ 测试代码 = ============

def test_letter_combinations():
    """
    测试电话号码的字母组合函数
    """
    solution = Solution()

    test_cases = [
        ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        ("", []),
        ("2", ["a", "b", "c"]),
        ("234", 27),  # 3*3*3 = 27 种组合
    ]

    for i, (digits, expected) in enumerate(test_cases):
        result = solution.letterCombinations(digits)
        print(f"测试{i + 1}: digits = '{digits}'")
        print(f"  结果: {result}")
        if isinstance(expected, int):
            print(f"  组合数量: {len(result)} (期望: {expected})")
            print(f"  {'✓ 通过' if len(result) == expected else '✗ 失败'}")
        else:
            print(f"  期望: {expected}")
            print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_letter_combinations()
