"""
LeetCode Hot 100 - 第46题
题目：全排列
描述：
    给定一个不含重复数字的数组 nums，返回其所有可能的全排列。
    你可以按 任意顺序 返回答案。

示例：
    输入：nums = [1,2,3]
    输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

    输入：nums = [0,1]
    输出：[[0,1],[1,0]]

    输入：nums = [1]
    输出：[[1]]

解题思路：
    方法一：回溯 - O(n! * n)
        使用 visited 数组记录已经使用的数字
        当选择了一个数字后，标记为已使用，然后递归

    方法二：交换法 - O(n! * n)
        不需要额外空间，通过交换元素实现

时间复杂度：O(n! * n)
空间复杂度：O(n) - 递归栈
"""


class Solution:
    def permute(self, nums):
        """
        全排列（回溯）

        Args:
            nums: List[int] - 数字数组

        Returns:
            List[List[int]] - 所有可能的全排列
        """
        result = []
        self.backtrack(nums, 0, result)
        return result

    def backtrack(self, nums, start, result):
        """
        回溯生成所有排列

        Args:
            nums: List[int] - 数字数组
            start: int - 当前处理的位置
            result: List[List[int]] - 结果列表
        """
        # 如果已经处理完所有位置，将当前排列加入结果
        if start == len(nums):
            result.append(nums[:])
            return

        # 尝试将每个未使用的数字放在当前位置
        for i in range(start, len(nums)):
            # 将 nums[i] 交换到当前位置 start
            nums[start], nums[i] = nums[i], nums[start]
            # 递归处理下一个位置
            self.backtrack(nums, start + 1, result)
            # 回溯，恢复原状
            nums[start], nums[i] = nums[i], nums[start]


# = ============ 测试代码 = ============

def test_permute():
    """
    测试全排列函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3], 6),
        ([0, 1], 2),
        ([1], 1),
        ([1, 2, 3, 4], 24),
    ]

    for i, (nums, expected_count) in enumerate(test_cases):
        result = solution.permute(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果数量: {len(result)} (期望: {expected_count})")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_permute()
