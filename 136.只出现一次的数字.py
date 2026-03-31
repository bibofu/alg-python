"""
LeetCode Hot 100 - 第136题
题目：只出现一次的数字
描述：
    给你一个非空整数数组，其中某个元素只出现一次，
    其余每个元素恰好出现两次。找出那个只出现了一次的元素。
    你必须设计并实现线性时间复杂度的算法，且不使用额外空间。

示例：
    输入：nums = [2,2,1]
    输出：1

    输入：nums = [4,1,2,1,2]
    输出：4

    输入：nums = [1]
    输出：1

解题思路：
    方法：位运算（异或）- O(n)
        异或运算的性质：
        1. a ^ a = 0
        2. a ^ 0 = a
        3. 异或运算满足交换律和结合律

        对所有元素进行异或运算，最终结果就是只出现一次的数字

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def singleNumber(self, nums):
        """
        只出现一次的数字（异或运算）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 只出现一次的元素
        """
        result = 0
        for num in nums:
            result ^= num
        return result


# = ============ 测试代码 = ============

def test_single_number():
    """
    测试只出现一次的数字函数
    """
    solution = Solution()

    test_cases = [
        ([2, 2, 1], 1),
        ([4, 1, 2, 1, 2], 4),
        ([1], 1),
        ([0, 0, 1], 1),
        ([5, 5, 6, 6, 7], 7),
        ([-1, -1, -2], -2),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.singleNumber(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_single_number()
