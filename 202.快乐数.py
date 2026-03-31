"""
LeetCode Hot 100 - 第202题
题目：快乐数
描述：
    编写一个算法来判断一个数 n 是不是快乐数。
    「快乐数」定义为：
        对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和。
        然后重复这个过程直到这个数变为 1，也可能是无限循环但始终变不到 1。
        如果这个过程结果为 1，那么这个数就是快乐数。
        如果 n 是快乐数就返回 true；不是，则返回 false。

示例：
    输入：n = 19
    输出：true
    解释：
        1^2 + 9^2 = 82
        8^2 + 2^2 = 68
        6^2 + 8^2 = 100
        1^2 + 0^2 + 0^2 = 1

    输入：n = 2
    输出：false

解题思路：
    方法：哈希表 - O(log n)
        使用哈希表记录出现过的数字
        如果出现过，说明会陷入循环，不是快乐数
        如果等于 1，是快乐数

时间复杂度：O(log n)
空间复杂度：O(1) - 哈希表最多存储常数个数
"""


class Solution:
    def isHappy(self, n):
        """
        快乐数

        Args:
            n: int - 正整数

        Returns:
            bool - 是否是快乐数
        """
        seen = set()

        while n != 1 and n not in seen:
            seen.add(n)
            # 计算平方和
            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10
            n = total

        return n == 1


# ============ 测试代码 ============

def test_is_happy():
    """测试快乐数函数"""
    solution = Solution()

    test_cases = [
        (19, True),
        (2, False),
        (1, True),
        (7, True),
        (10, True),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.isHappy(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_is_happy()
