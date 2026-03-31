"""
LeetCode Hot 100 - 第89题
题目：格雷码
描述：
    n 位格雷码序列是一个由 2^n 个整数组成的序列，其中：
        1. 每个整数都在范围 [0, 2^n - 1] 内（含端点）。
        2. 整数序列中第一个整数是 0。
        3. 一个整数到序列中下一个整数的二进制表示只有一位不同。
        4. 序列的最后一个整数和第一个整数的二进制表示也只有一位不同。
    给你一个整数 n，返回任一有效的 n 位格雷码序列。

示例：
    输入：n = 2
    输出：[0,1,3,2]

    输入：n = 1
    输出：[0,1]

解题思路：
    方法：递归 - O(2^n)
        n 位格雷码可以通过 n-1 位格雷码生成：
        1. 在 n-1 位格雷码前加 0
        2. 在 n-1 位格雷码的反向前加 1
        3. 合并两部分

时间复杂度：O(2^n)
空间复杂度：O(2^n)
"""


class Solution:
    def grayCode(self, n):
        """
        格雷码（递归）

        Args:
            n: int - 格雷码位数

        Returns:
            List[int] - n 位格雷码序列
        """
        if n == 0:
            return [0]

        # 获取 n-1 位格雷码
        prev_gray = self.grayCode(n - 1)
        result = []

        # 在前加 0
        for code in prev_gray:
            result.append(code)

        # 在反向前加 1
        for code in reversed(prev_gray):
            result.append(code | (1 << (n - 1)))

        return result


# ============ 测试代码 ============

def test_gray_code():
    """测试格雷码函数"""
    solution = Solution()

    test_cases = [
        (2, 4),
        (1, 2),
        (0, 1),
        (3, 8),
    ]

    for i, (n, expected_count) in enumerate(test_cases):
        result = solution.grayCode(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望数量: {expected_count}, {len(result)}")
        print(f"  结果: {result}")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_gray_code()
