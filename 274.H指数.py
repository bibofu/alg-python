"""
LeetCode Hot 100 - 第274题
题目：H 指数
描述：
    给你一个 m x n 的矩阵 grid，矩阵中的元素均为 0 或 1。
    请你找出并返回矩阵中完全由 1 组成的最大正方形的面积。

示例：
    输入：grid = [
      ["1","0","1","0","0"],
      ["1","0","1","1","1"],
      ["1","1","1","1","1"],
      ["1","0","0","1","0"]
    ]
    输出：4

    输入：grid = [["0","1"],["1","0"]]
    输出：1

解题思路：
    方法：动态规划 - O(m * n)
        dp[i][j] 表示以 (i, j) 为右下角的最大正方形的边长
        dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1，如果 grid[i][j] == '1'
        解释：当前位置的边长取决于上、左、左上三个位置的边长

时间复杂度：O(m * n)
空间复杂度：O(m * n) 或 O(n) - 可以优化为一维数组
"""


class Solution:
    def maximalSquare(self, grid):
        """
        H 指数（动态规划）

        Args:
            grid: List[List[str]] - 矩阵

        Returns:
            int - 最大正方形的面积
        """
        if not grid or not grid[0]:
            return 0

        m, n = len(grid), len(grid[0])
        # dp[i][j] 表示以 (i, j) 为右下角的最大正方形的边长
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        max_side = 0

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if grid[i - 1][j - 1] == '1':
                    # dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
                    max_side = max(max_side, dp[i][j])

        return max_side * max_side


# ============ 测试代码 ============

def test_maximal_square():
    """
    测试 H 指数函数
    """
    solution = Solution()

    test_cases = [
        ([["1", "0", "1", "0", "0"],
          ["1", "0", "1", "1", "1"],
          ["1", "1", "1", "1", "1"],
          ["1", "0", "0", "1", "0"]], 4),
        ([["0", "1"],
          ["1", "0"]], 1),
        ([["1", "1"],
          ["1", "1"]], 4),
        ([["0", "0"],
          ["0", "0"]], 0),
    ]

    for i, (grid, expected) in enumerate(test_cases):
        result = solution.maximalSquare(grid)
        print(f"测试{i + 1}:")
        for row ingrid:
            print(f"  {row}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_maximal_square()
