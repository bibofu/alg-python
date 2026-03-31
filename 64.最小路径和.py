"""
LeetCode Hot 100 - 第64题
题目：最小路径和
描述：
    给定一个包含非负整数的 m x n 网格 grid。
    请找出一条从左上角到右下角的路径，使得路径上的数字总和为最小。
    每次只能向下或者向右移动一步。

示例：
    输入：grid = [[1,3,1],[1,5,1],[4,2,1]]
    输出：7
    解释：因为路径 1→3→1→1→1 的总和最小。

    输入：grid = [[1,2,3],[4,5,6]]
    输出：12

解题思路：
    方法一：动态规划 - O(m*n)
        dp[i][j] 表示到达 (i, j) 的最小路径和
        dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

    方法二：原地修改 - O(m*n)
        直接在原 grid 上修改，不使用额外空间

时间复杂度：O(m*n)
空间复杂度：O(1) - 原地修改
"""


class Solution:
    def minPathSum(self, grid):
        """
        最小路径和（原地修改）

        Args:
            grid: List[List[int]] - 网格

        Returns:
            int - 最小路径和
        """
        if not grid or not grid[0]:
            return 0

        m, n = len(grid), len(grid[0])

        # 第一行：只能从左边来
        for j in range(1, n):
            grid[0][j] += grid[0][j - 1]

        # 第一列：只能从上面来
        for i in range(1, m):
            grid[i][0] += grid[i - 1][0]

        # 其他位置：从上面或左边来，取较小值
        for i in range(1, m):
            for j in range(1, n):
                grid[i][j] += min(grid[i - 1][j], grid[i][j - 1])

        return grid[-1][-1]


# = ============ 测试代码 = ============

def test_min_path_sum():
    """测试最小路径和函数"""
    solution = Solution()

    test_cases = [
        ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7),
        ([[1, 2, 3], [4, 5, 6]], 12),
        ([[1]], 1),
        ([[1, 2], [1, 1]], 3),
    ]

    for i, (grid, expected) in enumerate(test_cases):
        # 复制 grid，因为函数会修改原数组
        grid_copy = [row[:] for row in grid]
        result = solution.minPathSum(grid_copy)
        print(f"测试{i + 1}:")
        for row in grid:
            print(f"  {row}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_min_path_sum()
