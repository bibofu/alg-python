"""
LeetCode Hot 100 - 第190题
题目：颠倒二进制位
描述：
    给你一个无符号整数 n，返回其二进制表示中数字位相反排列后的值。

示例：
    输入：n = 432 (二进制 00000010100101000000)
    输出：964 (二进制 00000101001000000000)

    输入：n = 4294967293 (二进制 1111111111111111111111111111111111)
    输出：4294967293

解题思路：
    方法：逐位反转 - O(log n)
        每次取最后一位，将其放在结果的对应位置
        右移 n，左移 result

时间复杂度：O(log n)
空间复杂度：O(1)
"""


class Solution:
    def reverseBits(self, n):
        """
        颠倒二进制位

        Args:
            n: int - 无符号整数

        Returns:
            int - 颠倒后的二进制整数
        """
        result = 0

        for _ in range(32):  # 假设是 32 位整数
            # 取 n 的最后一位，放到 result 的最高位
            result = (result << 1) | (n & 1)
            # 右移 n
            n >>= 1

        return result


# ============ 测试代码 ============

def test_reverse_bits():
    """测试颠倒二进制位函数"""
    solution = Solution()

    test_cases = [
        (432, 964),
        (4294967293, 4294967293),
        (0, 0),
        (1, 2147483648),
        (2, 1073741824),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.reverseBits(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_reverse_bits()
