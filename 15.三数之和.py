"""
LeetCode Hot 100 - 第15题
题目：三数之和
描述：
    给你一个整数数组 nums，判断是否存在三元组 [nums[i], nums[j], nums[k]]
    满足 i != j、i != k 且 j != k，同时还满足 nums[i] + nums[j] + nums[k] == 0。
    请你返回所有和为 0 且不重复的三元组。
    注意：答案中不可以包含重复的三元组。

示例：
    输入：nums = [-1,0,1,2,-1,-4]
    输出：[[-1,-1,2],[-1,0,1]]

    输入：nums = [0,0,0,0]
    输出：[[0,0,0]]

解题思路：
    方法一：暴力枚举 - O(n^3)
        三重循环，枚举所有可能的组合

    方法二：排序 + 双指针 - O(n^2) 【推荐】
        1. 首先对数组进行排序
        2. 外层循环固定第一个数 nums[i]
        3. 使用双指针 left 和 right 在 nums[i+1:] 中查找两个数，使得它们的和为 -nums[i]
        4. 使用跳过重复元素的方式避免重复结果

时间复杂度：O(n^2)
空间复杂度：O(1) 或 O(n) - 取决于排序算法
"""


class Solution:
    def threeSum(self, nums):
        """
        三数之和

        Args:
            nums: List[int] - 整数数组

        Returns:
            List[List[int]] - 所有三元组
        """
        # 排序
        nums.sort()
        result = []
        n = len(nums)

        # 外层循环：固定第一个数
        for i in range(n - 2):
            # 剪枝：如果第一个数大于0，后面的数都大于0，不可能找到和为0的三元组
            if nums[i] > 0:
                break

            # 跳过重复的第一个数
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 双指针
            left, right = i + 1, n - 1
            target = -nums[i]

            while left < right:
                total = nums[left] + nums[right]

                if total == target:
                    # 找到一个三元组
                    result.append([nums[i], nums[left], nums[right]])

                    # 跳过重复的 left
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    # 跳过重复的 right
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    # 移动指针
                    left += 1
                    right -= 1
                elif total < target:
                    # 需要更大的和，移动 left
                    left += 1
                else:
                    # 需要更小的和，移动 right
                    right -= 1

        return result


# = ============ 测试代码 = ============

def test_three_sum():
    """测试三数之和函数"""
    solution = Solution()

    test_cases = [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([], []),
        ([0, 0], []),
        ([1, 2, -2, -1], []),
        ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]]),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.threeSum(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果: {result}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_three_sum()
