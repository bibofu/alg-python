"""
LeetCode Hot 100 - 第20题
题目：有效的括号
描述：
    给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s，判断字符串是否有效。
    有效字符串需满足：
        1. 左括号必须用相同类型的右括号闭合。
        2. 左括号必须以正确的顺序闭合。
        3. 每个右括号都有一个对应的相同类型的左括号。

示例：
    输入：s = "()"
    输出：true

    输入：s = "()[]{}"
-> 输出：true

    输入：s = "(]"
    输 fancut：false

解题思路：
    方法：栈 - O(n)
        遍历字符串，遇到左括号入栈，遇到右括号出栈并检查是否匹配
        最后检查栈是否为空

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def isValid(self, s):
        """
        有效的括号（栈）

        Args:
            s: str - 字符串

        Returns:
            bool - 字符串是否有效
        """
        # 括号映射
        bracket_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        stack = []

        for char in s:
            # 如果是左括号，入栈
            if char in bracket_map.values():
                stack.append(char)
            # 如果是右括号
            elif char in bracket_map:
                # 栈为空或栈顶不匹配，返回 False
                if not stack or stack[-1] != bracket_map[char]:
                    return False
                # 弹出栈顶
                stack.pop()
            else:
                # 其他字符，无效
                return False

        # 栈为空则有效
        return len(stack) == 0


# = ============ 测试代码 = ============

def test_is_valid():
    """
    测试有效的括号函数
    """
    solution = Solution()

    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("", True),
        ("((()))", True),
        ("((())", False),
    ]

    for i, (s, expected) in enumerate(test_cases):
        result = solution.isValid(s)
        print(f"测试{i + 1}: s = '{s}'")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_valid()
