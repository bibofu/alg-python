"""
LeetCode Hot 100 - 第90题
题目：子集 II
描述：
    给你一个整数数组 nums，其中可能包含重复元素。
    请你返回该数组所有可能的子集（幂集）。
    解集不能包含重复的子集。返回的解集中，子集可以按任意顺序排列。

示例：
    输入：nums = [1,2,2]
    输出：[[],[1],[1,2],[1,2,2],[2],[2,2]]

    输入：nums = [0]
    输出：[[],[0]]

解题思路：
    方法：回溯 + 排序 - O(n * 2^n)
        先排序数组，方便跳过重复元素

时间复杂度：O(n * 2^n)
空间复杂度：O(n * 2^n)
"""


class Solution:
    def subsetsWithDup(self, nums):
        """
        子集 II（回溯）

        Args:
            nums: List[int] - 整数数组

        Returns:
            List[List[int]] - 所有可能的子集
        """
        # 排序方便跳过重复元素
        nums.sort()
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
            # 跳过重复元素
            if i > start and nums[i] == nums[i - 1]:
                continue

            # 选择当前元素
            current.append(nums[i])
            # 递归
            self.backtrack(nums, i + 1, current, result)
            # 回溯
            current.pop()


# ============ 测试代码 ============

def test_subsets_with_dup():
    """测试子集 II 函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 2], 6),
        ([0], 2),
        ([1, 1, 1], 4),
        ([1, 2], 4),
    ]

    for i, (nums, expected_count) in enumerate(test_cases):
        result = solution.subsetsWithDup[1])
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  子集数量: {len(result)} (期望: {expected_count})")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_subsets_with_dup()
