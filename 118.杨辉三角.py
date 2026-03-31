"""
LeetCode Hot 100 - 第118题
题目：杨辉三角
描述：
    给定一个非负整数 numRows，生成「杨辉三角」的前 numRows 行。
    在「杨辉三角」中，每个数是它左上方和右上方的数的和。

示例：
    输入：numRows = 5
    输出：[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

    输入：numRows = 1
    输出：[[1]]

解题思路：
    方法：动态规划 - O(n^2)
        第一行：[1]
        其他行：首尾都是 1，中间元素 = 上一行的左上方 + 右上方

时间复杂度：O(n^2)
空间复杂度：O(n^2)
"""


class Solution:
    def generate(self, numRows):
        """
        杨辉三角

        Args:
            numRows: int - 行数

        Returns:
            List[List[int]] - 杨辉三角
        """
        if numRows == 0:
            return []

        triangle = [[1]]

        for i in range(1, numRows):
            row = [1] * (i + 1)
            # 中间元素 = 上一行的左上方 + 右上方
            for j in range(1, i):
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
            triangle.append(row)

        return triangle


# ============ 测试代码 ============

def test_generate():
    """测试杨辉三角函数"""
    solution = Solution()

    test_cases = [
        (5, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]),
        (1, [[1]]),
        (0, []),
        (3, [[1], [1, 1], [1, 2, 1]]),
    ]

    for i, (numRows, expected) in enumerate(test_cases):
        result = solution.generate(numRows)
        print(f"测试{i + 1}: numRows = {numRows}")
        print(f"  期望: {expected}")
        print(f"  结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_generate()
