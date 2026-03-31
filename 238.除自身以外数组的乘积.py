"""
LeetCode Hot 100 - 第238题
题目：除自身以外数组的乘积
描述：
    给你一个整数数组 nums，返回数组 answer，其中 answer[i] 等于 nums 中除 nums[i] 之外其余各元素的乘积。
    题目数据保证数组之中任意元素的前缀积和后缀积都在 32 位整数范围内。
    请不要使用除法，且在 O(n) 时间复杂度内完成此题。

示例：
    输入：nums = [1, 2, 3, 4]
    输出：[24, 12, 8, 6]
    解释：
        给定数组 [1,2,3,4]
        answer[0] = 2 * 3 * 4 = 24
        answer[1] = 1 * 3 * 4 = 12
        answer[2] = 1 * 2 * 4 = 8
        answer[3] = 1 * 2 * 3 = 6

    输入：nums = [-1, 1, 0, -3, 3]
    输出：[0, 0, 9, 0, 0]

解题思路：
    方法：前缀积后缀积 - O(n)
    - prefix[i] = nums[0] * nums[1] * ... * nums[i]
    - suffix[i] = nums[i] * nums[i+1] * ... * nums[n-1]
    - answer[i] = prefix[i-1] * suffix[i+1]

时间复杂度：O(n)
空间复杂度：O(n)
"""

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        除自身以外数组的乘积

        Args:
            nums: List[int] - 整数数组

        Returns:
            List[int] - 结果数组
        """
        n = len(nums)

        # prefix[i] = nums[0] * nums[1] * ... * nums[i]
        prefix = [1] * n
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        # suffix[i] = nums[i] * nums[i+1] * ... * nums[n-1]
        suffix = [1] * n
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        # answer[i] = prefix[i-1] * suffix[i+1]
        answer = [1] * n
        for i in range(n):
            left = prefix[i - 1] if i > 0 else 1
            right = suffix[i + 1] if i < n - 1 else 1
            answer[i] = left * right

        return answer


# ============ 测试代码 ============

def test_product_except_self():
    """测试除自身以外数组的乘积函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
        ([1], [1]),
        ([1, 2], [2, 1]),
        ([0, 0], [0, 0]),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.productExceptSelf(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_product_except_self()
