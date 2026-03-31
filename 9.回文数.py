"""
LeetCode Hot 100 - 第9题
题目：回文数
描述：
    给你一个整数 x，如果 x 是一个回文整数，返回 true；否则，返回 false。
    回文数是指正序（从左向右）和倒序（从右向左）读都是一样的整数。

示例：
    输入：x = 121
    输出：true

    输入：x = -121
    输出：false
    解释：从左向右读, 为 -121 。 从右向左读, 为 121- 。因此它不是一个回文数。

    输入：x = 10
    输出：false
    解释：从右向左读, 为 01 。因此它不是一个回文数。

解题思路：
    方法一：反转数字 - O(log|x|)
        反转数字，比较是否相等

    方法二：双指针（字符串）- O(log|x|)
        转换为字符串，使用双指针

时间复杂度：O(log|x|)
空间复杂度：O(1)
"""


class Solution:
    def isPalindrome(self, x):
        """
        回文数

        Args:
            x: int - 整数

        Returns:
            bool - 是否是回文数
        """
        # 负数不是回文数
        if x < 0:
            return False

        original = x
        reversed_num = 0

        while x > 0:
            digit = x % 10
            x = x // 10
            reversed_num = reversed_num * 10 + digit

        return original == reversed_num


# ============ 测试代码 ============

def test_is_palindrome():
    """测试回文数函数"""
    solution = Solution()

    test_cases = [
        (121, True),
        (-121, False),
        (10, False),
        (0, True),
        (11, True),
        (12321, True),
        (123321, True),
        (123, False),
    ]

    for i, (x, expected) in enumerate(test_cases):
        result = solution.isPalindrome(x)
        print(f"测试{i + 1}: x = {x}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_palindrome()
