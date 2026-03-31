"""
LeetCode Hot 100 - 第260题
题目：只出现一次的数字 II
描述：
    给你一个整数数组 nums，除某个元素只出现一次外，
    其余每个元素都恰出现三次。请你找出并返回那个只出现了一次的元素。

示例：
    输入：nums = [2, 2, 3, 2]
    输出：3

    输入：nums = [0, 1, 0, 1, 0, 1, 99]
    输出：99

解题思路：
    方法：位计数 - O(n)
    对于每个数的每个二进制位，统计该位出现的次数
    如果某位出现的次数 % 3 == 1，说明只出现一次的数在该位是 1

时间复杂度：O(n)
空间复杂度：O(1)
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        只出现一次的数字 II（位计数）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 只出现一次的元素
        """
        # 统计每个二进制位出现的次数
        # 32 位整数
        bit_count = [0] * 32

        for num in nums:
            for i in range(32):
                # 获取当前位
                bit = (num >> i) & 1
                # 累加该位的出现次数
                bit_count[i] += bit

        # 组合结果
        result = 0
        for i in range(32):
            # 如果该位出现的次数 % 3 == 1，说明只出现一次的数在该位是 1
            if bit_count[i] % 3 == 1:
                result |= (1 << i)

        return result


# ============ 测试代码 ============

def test_single_number():
    """测试只出现一次的数字 II 函数"""
    solution = Solution()

    test_cases = [
        ([2, 2, 3, 2], 3),
        ([0, 1, 0, 1, 0, 1, 99], 99),
        ([5, 5, 5, 6], 6),
        ([1, 1, 1, 1, 2], 2),
        ([1, 1, 1, 2], 2),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.singleNumber(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_single_number()
