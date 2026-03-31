"""
LeetCode Hot 100 - 第32题
题目：最长有效括号
描述：
    给你一个只包含 '(' 和 ')' 的字符串，找出最长有效（格式正确且连续）括号子串的长度。

示例：
    输入：s = "(()"
    输出：2
    解释：最长有效括号子串是 "()"

    输入：s = ")()())"
    输出：4
    解释：最长有效括号子串是 "()()"

    输入：s = ""
    输出：0

解题思路：
    方法：栈 - O(n)
        使用栈存储括号的索引
        当遇到 ')' 时，弹出栈顶
        如果栈为空，说明 ')' 没有对应的 '('，记录无效位置
        否则，计算当前有效括号长度 = 当前索引 - 栈顶索引

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def longestValidParentheses(self, s):
        """
        最长有效括号（栈）

        Args:
            s: str - 字符串

        Returns:
            int - 最长有效括号长度
        """
        max_length = 0
        stack = [-1]  # 初始化为 -1，方便计算长度

        for i, char in enumerate(s):
            if char == '(':
                # 记录 '(' 的索引
                stack.append(i)
            else:
                # 弹出栈顶
                stack.pop()
                # 如果栈为空，说明 ')' 没有对应的 '('
                if not stack:
                    stack.append(i)  # 记录无效位置
                else:
                    # 计算当前有效括号长度
                    max_length = max(max_length, i - stack[-1])

        return max_length


# ============ 测试代码 ============

def test_longest_valid_parentheses():
    """
    测试最长有效括号函数
    """
    solution = Solution()



    test_cases = [
        ("(()", 2),
        (")()())", 4),
        ("", 0),
        ("()(()", 2),
        ("()(())", 6),
        ("((()))", 6),
        ("(()())", 6),
    ]

    for i, (s, expected) in enumerate(test_cases):
        result = solution.longestValidParentheses(s)
        print(f"测试{i + 1}: s = '{s}'")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_longest_valid_parentheses()
