"""
LeetCode Hot 100 - 第34题
题目：在排序数组中查找元素的第一个和最后一个位置
描述：
    给定一个按照升序排列的整数数组 nums，和一个目标值 target。
    找出给定目标值在数组中的开始位置和结束位置。
    如果数组中不存在目标值 target，返回 [-1, -1]。
    你必须设计并实现时间时间复杂度为 O(log n) 的算法解决此问题。

示例：
    输入：nums = [5,7,7,8,8,10], target = 8
    输出：[3,4]

    输入：nums = [5,7,7,8,8,10], target = 6
    输出：[-1,-1]

    输入：nums = [], target = 0
    输出：[-1,-1]

解题思路：
    方法：二分查找 - O(log n)
        分别使用二分查找找最左和最右的位置

时间复杂度：O(log n)
空间复杂度：O(1)
"""


class Solution:
    def searchRange(self, nums, target):
        """
        在排序数组中查找元素的第一个和最后一个位置（二分查找）

        Args:
            nums: List[int] - 排序数组
            target: int - 目标值

        Returns:
            List[int] - [开始位置, 结束位置]
        """
        if not nums:
            return [-1, -1]

        # 找最左的位置
        left = self.find_left(nums, target)
        if left == -1:
            return [-1, -1]

        # 找最右的位置
        right = self.find_right(nums, target)

        return [left, right]

    def find_left(self, nums, target):
        """
        找最左的位置

        Args:
            nums: List[int] - 排序数组
            target: int - 目标值

        Returns:
            int - 最左的位置，不存在返回 -1
        """
        left, right = 0, len(nums) - 1
        result = -1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                result = mid
                right = mid - 1  # 继续往左找
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return result

    def find_right(self, nums, target):
        """
        找最右的位置

        Args:
            nums: List[int] - 排序数组
            target: int - 目标值

        Returns:
            int - 最右的位置，不存在返回 -1
        """
        left, right = = 0, len(nums) - 1
        result = -1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                result = mid
                left = mid + 1  # 继续往右找
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return result


# ============ 测试代码 ============

def test_search_range():
    """
    测试在排序数组中查找元素的第一个和最后一个位置函数
    """
    solution = Solution()

    test_cases = [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
        ([2, 2], 2, [0, 1]),
        ([1], 1, [0, 0]),
    ]

    for i, (nums, target, expected) in enumerate(test_cases):
        result = solution.searchRange(nums, target)
        print(f"测试{i + 1}: nums = {nums}, target = {target}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_search_range()
