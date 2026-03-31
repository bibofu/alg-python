"""
LeetCode Hot 100 - 第119题
题目：杨辉三角 II
描述：
    给定一个非负索引 rowIndex，返回「杨辉三角」的第 rowIndex 行。
    在「杨辉三角」中，每个数是它左上方和右上方的数的和。

示例：
    输入：rowIndex = 3
    输出：[1,3,3,1]

    输入：rowIndex = 0
    输出：[1]

    输入：rowIndex = 1
    输出：[1,1]

解题思路：
    方法一：动态规划 - O(n^2)
        生成整个杨辉三角

    方法二：组合数学 - O(n)
        C(n, k) = C(n, k-1) * (n-k+1) / k
        杨辉三角第 n 行的第 k 个元素 = C(n, k)

时间复杂了：O(n^2) - 方法一；O(n) - 方法二
空间复杂度：O(n)
"""


class Solution:
    def getRow(self, rowIndex):
        """
        杨辉三角 II（组合数学）

        Args:
            rowIndex: int - 行索引

        Returns:
            List[int] - 第 rowIndex 行
        """
        row = [1] * (rowIndex + 1)

        # 计算组合数 C(rowIndex, k)
        for i in range(1, rowIndex + 1):
            # C(n, k) = C(n, k-1) * (n-k+1) / k
            row[i] = row[i - 1] * (rowIndex - i + 1) // i

        return row


# ============ 测试代码 ============

def test_get_row():
    """测试杨辉三角 II 函数"""
    solution = Solution()

    test_cases = [
        (3, [1, 3, 3, 1]),
        (0, [1]),
        (1, [1, 1]),
        (4, [1, 4, 6, 4, 1]),
        (2, [1, 2, 1]),
    ]

    for i, (rowIndex, expected) in enumerate(test_cases):
        result = solution.getRow(rowIndex)
        print(f"测试{i + 1}: rowIndex = {rowIndex}")
        print(f"  期望: {expected}")
        print(f"  结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_get_row()
