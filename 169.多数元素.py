"""
LeetCode Hot 100 - 第169题
题目：多数元素
描述：
    给定一个大小为 n 的数组 nums，返回其中的多数元素。
    多数元素是指在数组中出现次数大于 n / 2 的元素。
    你可以假设数组是非空的，且给定的数组总是存在多数元素。

示例：
    输入：nums = [3,2,3]
    输出：3

    输入：nums = [2,2,1,1,1,2,2]
    输出：2

解题思路：
    方法一：哈希表 - O(n)
        统计每个元素出现的次数

    方法二：排序 - O(n log n)
        排序后，中间位置一定是多数元素

    方法三：摩尔投票法 - O(n) 【推荐】
        维护一个候选 candidate 和计数 count
        当 count == 0 时，更新 candidate 为当前元素，count = 1
        如果当前元素 == candidate，count += 1
        否则 count -= 1

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def majorityElement(self, nums):
        """
        多数元素（摩尔投票法）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 多数元素
        """
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num
                count = 1
            elif num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


# = ============ 测试代码 = ============

def test_majority_element():
    """
    测试多数元素函数
    """
    solution = Solution()

    test_cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([1, 1, 2, 2, 1], 1),
        ([2, 2, 1, 1, 1, 2, 2, 2], 2),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.majorityElement(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_majority_element()
