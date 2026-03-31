"""
LeetCode Hot 100 - 第22题
题目：括号生成
描述：
    数字 n 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且有效的括号组合。

示例：
    输入：n = 3
    输出：["((()))","(()())","(())()","()(())","()()()"]

    输入：n = 1
    输出：["()"]

解题思路：
    方法：回溯 - O(4^n / sqrt(n)) - 卡特兰数
        维护两个变量：left 表示已经使用的左括号数，right 表示已经使用的右括号数
        约束条件：
        1. left < n：可以添加左括号
        2. right < left：可以添加右括号（右括号数量不能超过左括号数量）

时间复杂度：O(4^n / sqrt(n)) - 卡特兰数
空间复杂度：O(n) - 递归栈
"""


class Solution:
    def generateParenthesis(self, n):
        """
        括号生成（回溯）

        Args:
            n: int - 括号对数

        Returns:
            List[str] - 所有可能的有效括号组合
        """
        result = []
        self.backtrack(n, 0, 0, '', result)
        return result

    def backtrack(self, n, left, right, current, result):
        """
        回溯生成所有有效的括号组合

        Args:
            n: int - 括号对数
            left: int - 已使用的左括号数
            right: int - 已使用的右括号数
            current: str - 当前组合
            result: List[str] - 结果列表
        """
        # 如果已经使用了 n 对括号，将当前组合加入结果
        if len(current) == 2 * n:
            result.append(current)
            return

        # 如果左括号数小于 n，可以添加左括号
        if left < n:
            self.backtrack(n, left + 1, right, current + '(', result)

        # 如果右括号数小于左括号数，可以添加右括号
        if right < left:
            self.backtrack(n, left, right + 1, current + ')', result)


# = ============ 测试代码 = ============

def test_generate_parenthesis():
    """
    测试括号生成函数
    """
    solution = Solution()

    test_cases = [
        (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
        (1, ["()"]),
        (0, [""]),
        (2, ["(())", "()()"]),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.generateParenthesis(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  结果: {result}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_generate_parenthesis()
