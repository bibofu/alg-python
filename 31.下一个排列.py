"""
LeetCode Hot 100 - 第31题
题目：下一个排列
描述：
    整数数组的一个排列就是其所有成员以序列或线性顺序排列。
    例如，perm = [1,2,3]，其排列为 [1,2,3]、[1,3,2]、[2,1,3]、[2,3,1]、[3,1,2]、[3,2,1]。
    下一个排列是指将这个排列变为字典序更大的下一个排列。
    如果不存在下一个更大的排列，则将排列重置为最小的排列（即按升序排列）。

示例：
    输入：nums = [1,2,3]
    输出：[1,3,2]

    输入：nums = [3,2,1]
    输出：[1,2,3]

    输入：nums = [1,1,5]
    输出：[1,5,1]

解题思路：
    方法：从后往前找 - O(n)
        1. 从后往前找第一个不满足升序的数 nums[i]
        2. 如果找到了，从后往前找第一个大于 nums[i] 的数 nums[j]，交换它们
        3. 反转 nums[i+1:] 部分
        4. 如果没找到（已经是最大排列），反转整个数组

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def nextPermutation(self, nums):
        """
        下一个排列

        Args:
            nums: List[int] - 整数数组（就地修改）
        """
        n = len(nums)
        if n <= 1:
            return

        # 1. 从后往前找第一个不满足升序的数
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            # 2. 从后往前找第一个大于 nums[i] 的数
            j = n - 1
            while j > i and nums[j] <= nums[i]:
                j -= 1
            # 交换
            nums[i], nums[j] = nums[j], nums[i]

        # 3. 反转 nums[i+1:] 部分
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


# ============ 测试代码 ============

def test_next_permutation():
    """
    测试下一个排列函数
    """
    solution = Solution()

    test_cases = [
        ([1, 2, 3], [1, 3, 2]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 1, 5], [1, 5, 1]),
        ([1], [1]),
        ([1, 3, 2], [2, 1, 3]),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        nums_copy = nums[:]
        solution.nextPermutation(nums_copy)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果: {nums_copy}, 期望: {expected}")
        print(f"  {'✓ 通过' if nums_copy == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_next_permutation()
