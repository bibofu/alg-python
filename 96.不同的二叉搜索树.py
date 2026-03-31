"""
LeetCode Hot 100 - 第96题
题目：不同的二叉搜索树
描述：
    给你一个整数 n，求恰由 n 个节点组成且节点值从 1 到 n 互不相同的二叉搜索树有多少种？
    返回满足题意的二叉搜索树的种数。

示例：
    输入：n = 3
    输出：5
    解释：有 5 种不同的二叉搜索树，分别是：
        1         3     3      2      1
         \\       /     /      / \\      \\
          3     2     1      1   3      2
         /     /       \\                 \\
        2     1         2                 3

    输入：n = 1
    输出：1

解题思路：
    方法一：动态规划 - O(n^2) 【推荐】
        卡特兰数问题
        dp[n] 表示 n 个节点能组成的不同二叉搜索树的数量

        递推公式：
        dp[n] = dp[0] * dp[n-1] + dp[1] * dp[n-2] + ... + dp[n-1] * dp[0]

        解释：
        对于每个 i 作为根节点：
        - 左子树有 i-1 个节点，有 dp[i-1] 种情况
        - 右子树有 n-i 个节点，有 dp[n-i] 种情况
        - 以 i 为根的树有 dp[i-1] * dp[n-i] 种情况

时间复杂度：O(n^2)
空间复杂度：O(n)
"""


class Solution:
    def numTrees(self, n):
        """
        不同的二叉搜索树（动态规划）

        Args:
            n: int - 节点数量

        Returns:
            int - 不同二叉搜索树的数量
        """
        # dp[i] 表示 i 个节点能组成的不同二叉搜索树的数量
        dp = [0] * (n + 1)
        dp[0] = 1  # 空树也是一种情况
        dp[1] = 1  # 只有一个节点只有一种情况

        for i in range(2, n + 1):
            # 对于每个 j 作为根节点
            for j in range(1, i + 1):
                # 左子树有 j-1 个节点，右子树有 i-j 个节点
                dp[i] += dp[j - 1] * dp[i - j]

        return dp[n]


# = ============ 测试代码 = ============

def test_num_trees():
    """测试不同的二叉搜索树函数"""
    solution = Solution()

    test_cases = [
        (3, 5),
        (1, 1),
        (2, 2),
        (4, 14),
        (5, 42),
        (0, 1),
    ]

    for i, (n, expected) in enumerate(test_cases):
        result = solution.numTrees(n)
        print(f"测试{i + 1}: n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_num_trees()
