"""
LeetCode Hot 100 - 第47题
题目：全排列 II
描述：
    给定一个可包含重复数字的序列 nums，返回所有不重复的全排列。
    你可以按任意顺序返回答案。

示例：
    输入：nums = [1,1,2]
    输出：[[1,1,2],[1,2,1],[2,1,1]]

    输入：nums = [1,2,3]
    输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

解题思路：
    方法：回溯 + 排序 - O(n!)
        先排序数组，方便跳过重复元素
        使用 visited 数组记录已经使用的元素

时间复杂度：O(n!)
空间复杂度：O(n)
"""


class Solution:
    def permuteUnique(self, nums):
        """
        全排列 II（回溯）

        Args:
            nums: List[int] - 数字数组

        Returns:
            List[List[int]] - 所有可能的全排列
        """
        # 排序方便跳过重复元素
        nums.sort()
        result = []
        used = [False] * len(nums)

        self.backtrack(nums, [], used, result)
        return result

    def backtrack(self, nums, current, used, result):
        """
        回溯生成所有排列

        Args:
            nums: List[int] - 数字数组
            current: List[int] - 当前排列
            used: List[bool] - 使用标记
            result: List[List[int]] - 结果列表
        """
        # 如果已经处理完所有位置，将当前排列加入结果
        if len(current) == len(nums):
            result.append(current[:])
            return

        # 尝试将每个未使用的数字放在当前位置
        for i in range(len(nums)):
            # 如果已经使用，跳过
            if used[i]:
                continue

            # 跳过重复元素：如果当前元素与前一个元素相同，
            # 且前一个元素未被使用（说明前一个元素在同一层已经被考虑过）
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue

            # 选择当前元素
            used[i] = True
            current.append(nums[i])
            # 递归
            self.backtrack(nums, current, used, result)
            # 回溯
            current.pop()
            used[i] = False


# ============ 测试代码 ============

def test_permute_unique():
    """测试全排列 II 函数"""
    solution = Solution()

    test_cases = [
        ([1, 1, 2], 3),
        ([1, 2, 3], 6),
        ([1, 1], 1),
        ([1, 1, 1, 1], 1),
    ]

    for i, (nums, expected_count) in enumerate(test_cases):
        result = solution.permuteUnique(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果数量: {len(result)} (期望: {expected_count})")
        print(f"  结果: {result}")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_permute_unique()
