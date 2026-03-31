"""
LeetCode Hot 100 - 第150题
题目：逆波兰表达式求值
描述：
    给你一个字符串数组 tokens，表示一个逆波兰表达式，请计算该表达式。
    返回一个表示表达式值的整数。
    注意：有效的算符包括 '+'、'-'、'*' 和 '/' 。
    每个操作数可以是整数或另一个逆波兰表达式。

示例：
    输入：tokens = ["2","1","+","3","*"]
    输出：9
    解释：该表达式转换为常见的中缀算术表达式：((2 + 1) * 3) = 9

    输入：tokens = ["4","13","5","/","+"]
    输出：6
    解释：(4 + (13 / 5)) = 6

解题思路：
    方法：栈 - O(n)
        遍历 tokens，遇到数字压栈，遇到运算符弹出两个数字计算
        计算结果压栈

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def evalRPN(self, tokens):
        """
        逆波兰表达式求值（栈）

        Args:
            tokens: List[str] - 逆波兰表达式

        Returns:
            int - 表达式的值
        """
        stack = []

        for token in tokens:
            # 如果是运算符
            if token in '+-*/':
                # 弹出两个操作数
                b = stack.pop()
                a = stack.pop()

                # 计算结果
                if token == '+':
                    result = a + b
                elif token == '-':
                    result = a - b
                elif token == '*':
                    result = a * b
                else:  # token == '/'
                    result = int(a / b)  # 向零取整

                stack.append(result)
            else:
                # 是数字，压栈
                stack.append(int(token))

        return stack[0]


# ============ 测试代码 ============

def test_eval_rpn():
    """
    测试逆波兰表达式求值函数
    """
    solution = Solution()

    test_cases = [
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
        (["3", "4", "+"], 7),
    ]

    for i, (tokens, expected) in enumerate(test_cases):
        result = solution.evalRPN(tokens)
        print(f"测试{i + 1}: tokens = {tokens}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_eval_rpn()
