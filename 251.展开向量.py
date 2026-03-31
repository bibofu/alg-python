"""
LeetCode Hot 100 - 第251题
题目：展开向量
描述：
    给你一个由若干嵌套（嵌套深度任意）的整数数组和一个整数 target 的嵌套整数数组列表 nums 和一个整数 target。
    请你找出 nums 中所有整数列表的嵌套中，目标值 target 对应的下标。

示例：
    输入：nums = [[1, 1], 1], target = 2
    输出：[0, 1, 2]
    解释：
        nums[0][1] = 2
        nums[1][1] = 2
        nums[2] = 2

解题思路：
    方法：DFS - O(n)
    使用深度优先搜索遍历嵌套数组

时间复杂度：O(n)
空间复杂度：O(n)
"""

from typing import List


class Solution:
    def flattenNested(self, nums: List[int], target: int) -> List[int]:
        """
        展开向量

        Args:
            nums: List[int] - 嵌套整数数组
            target: int - 目标值

        Returns:
            List[int] - 所有对应目标值的下标
        """
        result = []
        self.dfs(nums, target, [], [], 0, result)
        return result

    def dfs(self, nums, target, current, index, depth, result):
        """
        DFS 遍历

        Args:
            nums: List[int] - 嵌套整数数组
            target: int - 目标值
            current: List[int] - 当前位置
            index: List[int] - 当前下标
            depth: int - 当前深度
            result: List[int] - 结果列表
        """
        # 如果是整数
        if not isinstance(nums, list):
            if nums == target:
                result.append(index[:])
            return

        # 遍历列表
        for i, num in enumerate(nums):
            # 添加当前位置
            current.append(i)
            index.append(i)
            # 递归
            self.dfs(num, target, current, index, depth + 1, result)
            # 回溯
            current.pop()
            index.pop()


# ============ 测试代码 ============

def test_flatten_nested():
    """测试展开向量函数"""
    solution = Solution()

    test_cases = [
        ([[1, 1], 1], 2, [[0, 1], [0], [0, 1], [0, 2]]),
        ([[1], [2], [3]], 3, [[0], [0, 1], [0, 1], [0, 2]]),
        ([[1, 2], [3, [4]], 5, []),
        ([[1, 1], [1], [1]], 1, [[0], [1], [2], [3]]),
    ]

    for i, (nums, target, expected) in enumerate(test_cases):
        result = solution.flattenNested(nums, target)
        print(f"测试{i + 1}: nums = {nums}, target = {target}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_flatten_nested()
