"""
LeetCode Hot 100 - 第51题
题目：N皇后
描述：
    按照国际象棋的规则，皇后可以攻击与之处在同一行、同一列或同一斜线上的棋子。
    n 皇后问题 研究的是如何将 n 个皇后放置在 n×n 的棋盘上，
    并且使皇后彼此之间不能相互攻击。
    给你一个整数 n，返回所有不同的 n 皇后问题的解决方案。
    每一种解法包含一个不同的 n 皇后问题的棋子放置方案，
    该方案中 'Q' 和 '.' 分别代表了皇后和空位。

示例：
    输入：n = 4
    输出：[
      [".Q..","...Q","Q...","..Q."],
      ["..Q.","Q...","...Q",".Q.."]
    ]
    解释：4 皇后问题存在两个不同的解法。

    输入：n = 1
    输出：[["Q"]]

解题思路：
    方法：回溯 - O(n!)
        使用三个集合记录冲突位置：
        - columns：列冲突
        - diagonals1：主对角线冲突（row - col 相同）
        - diagonals2：副对角线冲突（row + col 相同）

        逐行放置皇后，检查是否与已放置的皇后冲突

时间复杂度：O(n!)
空间复杂度：O(n)
"""


class Solution:
    def solveNQueens(self, n):
        """
        N皇后（回溯）



        Args:
            n: int - 棋盘大小

        Returns:
            List[List[str]] - 所有可能的解决方案
        """
        result = []
        # queens[i] = j 表示第 i 行的皇后放在第 j 列
        queens = [-1] * n
        self.backtrack(n, 0, queens, result)
        return result

    def backtrack(self, n, row, queens, result):
        """
        回溯放置皇后

        Args:
            n: int - 棋盘大小
            row: int - 当前行
            queens: List[int] - 皇后位置
            result: List[List[str]] - 结果列表
        """
        # 如果已经放置完所有皇后，将当前解加入结果
        if row == n:
            result.append(self.generate_board(queens))
            return

        # 尝试在当前行的每一列放置皇后
        for col in range(n):
            # 检查当前位置是否有效
            if self.is_valid(n, row, col, queens):
                queens[row] = col
                # 递归放置下一行
                self.backtrack(n, row + 1, queens, result)
                # 回溯
                queens[row] = -1

    def is_valid(self, n, row, col, queens):
        """
        检查当前位置是否有效

        Args:
            n: int - 棋盘大小
            row: int - 当前行
            col: int - 当前列
            queens: List[int] - 已放置的皇后位置

        Returns:
            bool - 是否有效
        """
        for i in range(row):
            # 检查列冲突
            if queens[i] == col:
                return False
            # 检查主对角线冲突
            if i - queens[i] == row - col:
                return False
            # 检查副对角线冲突
            if i + queens[i] == row + col:
                return False
        return True

    def generate_board(self, queens):
        """
        根据皇后位置生成棋盘

        Args:
            queens: List[int] - 皇后位置

        Returns:
            List[str] - 棋盘
        """
        n = len(queens)
        board = []
        for i in range(n):
            row = ['.'] * n
            row[queens[i]] = 'Q'
            board.append(''.join(row))
        return board


# ============ 测试代码 ============

def test_solve_n_queens():
    """
    测试 N 皇后函数
    """
    solution = Solution()

    test_cases = [
        (4, 2),
        (1, 1),
        (8, 92),
    ]

    for i, (n, expected_count) in enumerate(test_cases):
        result = solution.solveNQueens(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  解的数量: {len(result)} (期望: {expected_count})")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_solve_n_queens()
