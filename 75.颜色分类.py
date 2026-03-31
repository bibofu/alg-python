"""
LeetCode Hot 100 - 第75题
题目：颜色分类
描述：
    给定一个包含红色、白色和蓝色，共 n 个元素的数组 nums，
    原地对它们进行排序，使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。
    我们使用整数 0、1 和 2 分别表示红色、白色和蓝色。
    必须在不使用库内置的 sort 函数的情况下解决这个问题。

示例：
    输入：nums = [2,0,2,1,1,0]
    输出：[0,0,1,1,2,2]

    输入：nums = [2,0,1]
    输出：[0,1,2]

解题思路：
    方法：三指针（荷兰国旗问题）- O(n)
        使用三个指针：left、current、right
        - left：指向 0 应该放置的位置
        - current：当前遍历的位置
        - right：指向 2 应该放置的位置

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def sortColors(self, nums):
        """
        颜色分类（三指针）

        Args:
            nums: List[int] - 颜色数组（0: 红色, 1: 白色, 2: 蓝色）
        """
        left = 0        # 0 应该放置的位置
        current = 0    # 当前遍历的位置
        right = len(nums) - 1  # 2 应该放置的位置

        while current <= right:
            if nums[current] == 0:
                # 交换到左边
                nums[left], nums[current] = nums[current], nums[left]
                left += 1
                current += 1
            elif nums[current] == 1:
                # 1 已经在正确的位置
                current += 1
            else:  # nums[current] == 2
                # 交换到右边
                nums[current], nums[right] = nums[right], nums[current]
                right -= 1
                # 注意：current 不增加，因为交换过来的元素还没有处理


# ============ 测试代码 ============

def test_sort_colors():
    """测试颜色分类函数"""
    solution = Solution()

    test_cases = [
        ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
        ([2, 0, 1], [0, 1, 2]),
        ([1], [1]),
        ([0], [0]),
        ([2], [2]),
        ([2, 2, 2, 0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 1, 1, 2, 2, 2]),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        # 复制 nums，因为函数会修改原数组
        nums_copy = nums[:]
        solution.sortColors(nums_copy)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {nums_copy}")
        print(f"  {'✓ 通过' if nums_copy == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_sort_colors()
