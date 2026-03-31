"""
LeetCode Hot 100 - 第79题
题目：单词搜索
描述：
    给定一个 m x n 二维字符网格 board 和一个字符串单词 word。
    如果 word 存在于网格中，返回 true；否则，返回 false。
    单词必须按照字母顺序，通过相邻的单元格内的字母构成，
    其中"相邻"单元格是那些水平相邻或垂直相邻的单元格。
    同一个单元格内的字母不允许被重复使用。

示例：
    输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
    输出：true

    输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
    输出：true

    输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
    输出：false

解题思路：
    方法：DFS + 回溯 - O(m * n * 3^L)
        对于网格中的每个位置，如果该位置的字符与 word 的第一个字符匹配，
        则从该位置开始 DFS
        使用 visited 数组记录已经访问过的单元格

时间复杂度：O(m * n * 3^L) - L 是单词长度
空间复杂度：O(L) - 递归栈
"""


class Solution:
    def exist(self, board, word):
        """
        单词搜索（DFS + 回溯）

        Args:
            board: List[List[str]] - 字符网格
            word: str - 目标单词

        Returns:
            bool - 单词是否存在于网格中
        """
        if not board or not board[0]:
            return False

        m, n = len(board), len(board[0])
        visited = [[False] * n for _ in range(m)]

        # 遍历网格中的每个位置
        for i in range(m):
            for j in range(n):
                # 如果该位置的字符与 word 的第一个字符匹配，则从该位置开始 DFS
                if board[i][j] == word[0]:
                    if self.dfs(board, word, i, j, 0, visited):
                        return True

        return False

    def dfs(self, board, word, row, col, index, visited):
        """
        DFS 搜索

        Args:
            board: List[List[str]] - 字符网格
            word: str - 目标单词
            row: int - 当前行
            col: int - 当前列
            index: int - 当前匹配的字符索引
            visited: List[List[bool]] - 访问标记

        Returns:
            bool - 是否能找到完整单词
        """
        # 如果已经匹配完所有字符，返回 True
        if index == len(word):
            return True

        # 越界检查
        m, n = len(board), len(board[0])
        if row < 0 or row >= m or col < 0 or col >= n:
            return False

        # 已访问或字符不匹配
        if visited[row][col] or board[row][col] != word[index]:
            return False

        # 标记当前单元格为已访问
        visited[row][col] = True

        # 向四个方向搜索
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for dr, dc in directions:
            if self.dfs(board, word, row + dr, col + dc, index + 1, visited):
                return True

        # 回溯，恢复访问标记
        visited[row][col] = False

        return False


# = ============ 测试代码 = ============

def test_exist():
    """
    测试单词搜索函数
    """
    solution = Solution()

    test_cases = [
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED", True),
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE", True),
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB", False),
        ([["a"]], "a", True),
        ([["a", "b"], ["c", "d"]], "abcd", True),
        ([["a", "b"], ["c", "d"]], "acdb", True),
    ]

    for i, (board, word, expected) in enumerate(test_cases):
        result = solution.exist(board, word)
        print(f"测试{i + 1}: word = '{word}'")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_exist()
