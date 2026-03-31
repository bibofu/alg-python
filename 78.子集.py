"""
LeetCode Hot 100 - 第78题
题目：子集
描述：
    给你一个整数数组 nums，数组中的元素互不相同。
    返回该数组所有可能的子集（幂集）。
    解集不能包含重复的子集。你可以按任意顺序返回解集。

示例：
    输入：nums = [1,2,3]
    输出：[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

    输入：nums = [0]
    输出：[[],[0]]

解题思路：
    方法一：回溯 - O(n * 2^n)
        对于每个元素，选择包含或不包含

    方法二：迭代 - O(n * 2^n)
        对于每个元素，将现有的所有子集加上该元素

时间复杂度：O(n * 2^n)
空间复杂度：O(n * 2^n)
"""


class Solution:
    def subsets(self, nums):
        """
        子集（回溯）

        Args:
            nums: List[int] - 整数数组

        Returns:
            List[List[int]] - 所有可能的子集
        """
        result = []
        self.backtrack(nums, 0, [], result)
        return result

    def backtrack(self, nums, start, current, result):
        """
        回溯生成所有子集

        Args:
            nums: List[int] - 整数数组
            start: int - 开始索引
            current: List[int] - 当前子集
            result: List[List[int]] - 结果列表
        """
        # 将当前子集加入结果
        result.append(current[:])

        # 从 start 开始，避免重复
        for i in range(start, len(nums)):
            # 选择当前元素
            current.append(nums[i])
            # 递归
            self.backtrack(nums, i + 1, current, result)
            # 回溯
            current.pop()


# ============ 测试代码 ============

def test_subsets():
    """测试子集函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3], 8),
        ([0], 2),
        ([], 1),
        ([1, 2], 4),
    ]

    for i, (nums, expected_count) in enumerate(test_cases):
        result = solution.subsets(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  子集数量: {len(result)} (期望: {expected_count})")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_subsets()
