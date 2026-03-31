"""
LeetCode Hot 100 - 第62题
题目：不同路径
描述：
    一个机器人位于一个 m x n 网格的左上角。
    机器人每次只能向下或者向右移动一步。
    机器人试图达到网格的右下角。
    问总共有多少条不同的路径？

示例：
    输入：m = 3, n = 7
    输出：28

    输入：m = 3, n = 2
    输出：3
    解释：从左上角开始，总共有 3 条路径可以到达右下角：
         1. 向右 -> 向右 -> 向下
         2. 向右 -> 向下 -> 向右
         3. 向下 -> 向右 -> 向右

    输入：m = 7, n = 3
    输出：28

解题思路：
    方法一：递归 - O(2^(m+n))
        f(i, j) = f(i-1, j) + f(i, j-1)
        边界条件：f(0, j) = 1, f(i, 0) = 1

    方法二：动态规划 - O(m*n)
        dp[i][j] 表示到达 (i, j) 的路径数
        dp[i][j] = dp[i-1][j] + dp[i][j-1]

    方法三：组合数学 - O(min(m, n))
        需要走 m-1 次向下和 n-1 次向右，总共 m+n-2 步
        答案 = C(m+n-2, m-1) = (m+n-2)! / ((m-1)! * (n-1)!)

时间复杂度：O(m*n)
空间复杂度：O(n) - 可以优化为一维数组
"""


class Solution:
    def uniquePaths(self, m, n):
        """
        不同路径（动态规划优化空间）

        Args:
            m: int - 网格行数
            n: int - 网格列数

        Returns:
            int - 不同路径的数量
        """
        # 使用一维数组优化空间
        # dp[j] 表示到达当前行第 j 列的路径数
        dp = [1] * n

        for i in range(1, m):
            for j in range(1, n):
                # dp[j] = dp[j] (从上面来) + dp[j-1] (从左边来)
                dp[j] += dp[j - 1]

        return dp[-1]


# = ============ 测试代码 = ============

def test_unique_paths():
    """测试不同路径函数"""
    solution = Solution()

    test_cases = [
        (3, 7, 28),
        (3, 2, 3),
        (7, 3, 28),
        (1, 1, 1),
        (1, 7, 1),
        (7, 1, 1),
        (2, 2, 2),
    ]

    for i, (m, n, expected) in enumerate(test_cases):
        result = solution.uniquePaths(m, n)
        print(f"测试{i + 1}: m = {m}, n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_unique_paths()
