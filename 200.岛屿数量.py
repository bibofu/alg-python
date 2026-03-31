"""
LeetCode Hot 100 - 第200题
题目：岛屿数量
描述：
    给你一个由 '1'（陆地）和 '0'（水）组成的的二维网格，
    请你计算网格中岛屿的数量。
    岛屿总是被水包围，并且每座岛屿只能由水平方向和/或竖直方向上相邻的陆地连接形成。
    此外，你可以假设该网格的四条边均被水包围。

示例：
    输入：grid = [
      ["1","1","1","1","0"],
      ["1","1","0","1","0"],
      ["1","1","0","0","0"],
      ["0","0","0","0","0"]
    ]
    输出：1

    输入：grid = [
      ["1","1","0","0","0"],
      ["1","1","0","0","0"],
      ["0","0","1","0","0"],
      ["0","0","","1","1"]
    ]
    输出：3

解题思路：
    方法一：DFS - O(m * n)
        遍历网格，当遇到 '1' 时，岛屿数量 +1，然后 DFS 标记所有相连的 '1' 为已访问

    方法二：BFS - O(m * n)
        使用队列进行 BFS

    方法三：并查集 - O(m * n)
        将相连的陆地合并到同一个集合

时间复杂度：O(m * n)
空间复杂度：O(m * n) - 最坏情况递归栈或队列
"""


class Solution:
    def numIslands(self, grid):
        """
        岛屿数量（DFS）

        Args:
            grid: List[List[str]] - 二维网格

        Returns:
            int - 岛屿数量
        """
        if not grid or not grid[0]:
            return 0

        m, n = len(grid), len(grid[0])
        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    count += 1
                    # DFS 标记所有相连的陆地
                    self.dfs(grid, i, j)

        return count

    def dfs(self, grid, row, col):
        """
        DFS 标记相连的陆地

        Args:
            grid: List[List[str]] - 二维网格
            row: int - 当前行
            col: int - 当前列
        """
        # 越界检查
        m, n = len(grid), len(grid[0])
        if row < 0 or row >= m or col < 0 or col >= n:
            return

        # 不是陆地或已访问
        if grid[row][col] != '1':
            return

        # 标记为已访问
        grid[row][col] = '0'

        # 向四个方向搜索
        self.dfs(grid, row + 1, col)
        self.dfs(grid, row - 1, col)
        self.dfs(grid, row, col + 1)
        self.dfs(grid, row, col - 1)


# = ============ 测试代码 = ============

def test_num_islands():
    """
    测试岛屿数量函数
    """
    solution = Solution()

    test_cases = [
        ([["1", "1", "1", "1", "0"],
          ["1", "1", "0", "1", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "0", "0", "0"]], 1),
        ([["1", "1", "0", "0", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "1", "0", "0"],
          ["0", "0", "0", "1", "1"]], 3),
        ([["0", "0", "0"],
          ["0", "0", "0"]], 0),
        ([["1", "1"],
          ["1", "1"]], 1),
    ]

    for i, (grid, expected) in enumerate(test_cases):
        # 复制 grid，因为函数会修改原数组
        grid_copy = [row[:] for row in grid]
        result = solution.numIslands(grid_copy)
        print(f"测试{i + 1}:")
        for row in grid:
            print(f"  {row}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_num_islands()
