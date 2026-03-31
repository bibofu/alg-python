"""
LeetCode Hot 100 - 第283题
题目：移动零
描述：
    给定一个数组 nums，编写一个函数将所有 0 移动到数组的末尾，
    同时保持非零元素的相对顺序。
    请注意，必须在不复制数组的情况下原地对数组进行操作。

示例：
    输入：nums = [0,1,0,3,12]
    输出：[1,3,12,0,0]

    输入：nums = [0]
    输出：[0]

解题思路：
    方法：双指针 - O(n)
        使用两个指针 left 和 right
        left 指向下一个非零元素应该放置的位置
        right 遍历数组

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def moveZeroes(self, nums):
        """
        移动零（双指针）

        Args:
            nums: List[int] - 整数数组
        """
        left = 0

        # 将非零元素移到前面
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left] = nums[right]
                left += 1

        # 将剩余位置填充为 0
        for i in range(left, len(nums)):
            nums[i] = 0


# = ============ 测试代码 = ============

def test_move_zeroes():
    """测试移动零函数"""
    solution = Solution()

    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1, 0, 0, 1], [1, 1, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        # 复制 nums，因为函数会修改原数组
        nums_copy = nums[:]
        solution.moveZeroes(nums_copy)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果: {nums_copy}, 期望: {expected}")
        print(f"  {'✓ 通过' if nums_copy == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_move_zeroes()
