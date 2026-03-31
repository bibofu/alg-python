"""
LeetCode Hot 100 - 第120题
题目：三角形最小路径和
描述：
    给定一个三角形 triangle，找出自顶向底的路径最小路径和。
    每一步只能移动到下一行中相邻的结点。
    相邻的结点在这里定义为下标与上一层结点下标相同或者等于上一层结点下标 + 1 的结点。

示例：
    输入：triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
    输出：11
    解释：如下面所示：
          2
         3 4
        6 5 7
       4 1 8 3
    自顶向下的最小路径和为 11（即，2 + 3 + 5 + 1 = 11）。

解题思路：
    方法一：动态规划（自顶向下）- O(n^2)
        dp[i][j] 表示从顶点到 (i, j) 的最小路径和
        dp[i][j] = triangle[i][j] + min(dp[i-1][j-1], dp[i-1][j])

    方法二：动态规划（自底向上）- O(n^2)
        从倒数第二行开始，每个元素选择下方两个较小值
        最终 dp[0][0] 就是答案

时间复杂度：O(n^2)
空间复杂度：O(n^2) 或 O(n) - 可以优化
"""


class Solution:
    def minimumTotal(self, triangle):
        """
        三角形最小路径和（自底向上）

        Args:
            triangle: List[List[int]] - 三角形

        Returns:
            int - 最小路径和
        """
        if not triangle:
            return 0

        n = len(triangle)

        # 从倒数第二行开始，向上处理
        for i in range(n - 2, -1, -1):
            for j in range(len(triangle[i])):
                # 选择下方两个较小值
                triangle[i][j] += min(triangle[i + 1][j], triangle[i + 1][j + 1])

        return triangle[0][0]


# ============ 测试代码 ============

def test_minimum_total():
    """测试三角形最小路径和函数"""
    solution = Solution()

    test_cases = [
        ([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]], 11),
        ([[-10]], -10),
        ([[1], [2, 3]], 3),
    ]

    for i, (triangle, expected) in enumerate(test_cases):
        # 复制 triangle，因为函数会修改原数组
        triangle_copy = [row[:] for row in triangle]
        result = solution.minimumTotal(triangle_copy)
        print(f"测试{i + 1}:")
        for row in triangle:
            print(f"  {row}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_minimum_total()
