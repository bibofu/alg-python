"""
LeetCode Hot 100 - 第448题
题目：找到所有数组中消失的数字
描述：
    给你一个含 n 个整数的数组 nums，其中 nums[i] 在区间 [1, n] 内。
    请你找出所有在 [1, n] 范围内但没有出现在 nums 中的数字，并以数组形式返回结果。

示例：
    输入：nums = [4,3,2,7,8,2,3,1]
    输出：[5,6]

    输入：nums = [1,1]
    输出：[2]

解题思路：
    方法一：哈希表 - O(n)
        将 nums 中的所有数存入集合
        遍历 [1, n] 检查哪些数不在集合中

    方法二：原地标记 - O(n) 【推荐】
        遍历数组，将 nums[abs(num) - 1] 标记为负数
        遍历数组，如果 nums[i] 为正数，说明 i + 1 没有出现过

时间复杂度：O(n)
空间复杂度：O(1) - 原地标记法
"""


class Solution:
    def findDisappearedNumbers(self, nums):
        """
        找到所有数组中消失的数字（原地标记）

        Args:
            nums: List[int] - 整数数组

        Returns:
            List[int] - 消失的数字
        """
        result = []

        # 遍历数组，将对应位置的数标记为负数
        for num in nums:
            # 使用绝对值，因为可能已经被标记过
            index = abs(num) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]

        # 遍历数组，找到仍然为正数的位置
        for i in range(len(nums)):
            if nums[i] > 0:
                result.append(i + 1)

        return result


# ============ 测试代码 ============

def test_find_disappeared_numbers():
    """
    测试找到所有数组中消失的数字函数
    """
    solution = Solution()

    test_cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),
        ([1, 1], [2]),
        ([1, 2, 3, 4, 5], []),
        ([2, 2], [1]),
        ([1], []),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        # 复制 nums，因为函数会修改原数组
        nums_copy = nums[:]
        result = solution.findDisappearedNumbers(nums_copy)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  结果: {result}, 期望: {expected}")
        print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_find_disappeared_numbers()
