"""
LeetCode Hot 100 - 第485题
题目：最大连续 1 的个数
描述：
    给定一个二进制数组 nums，计算其中最大连续 1 的个数。

示例：
    输入：nums = [1,1,0,1,1,1]
    输出：3
    解释：开头的两位和最后的三位都是连续 1 ，所以最大连续 1 的个数是 3。

    输入：nums = [1,0,1,1,0,1,1]
    输出：2

解题思路：
    方法：一次遍历 - O(n)
        维护当前连续 1 的个数和最大连续 1 的个数
        遇到 1 时，当前个数 +1
        遇到 0 时，当前个数重置为 0

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def findMaxConsecutiveOnes(self, nums):
        """
        最大连续 1 的个数

        Args:
            nums: List[int] - 二进制数组

        Returns:
            int - 最大连续 1 的个数
        """
        max_count = 0
        current_count = 0

        for num in nums:
            if num == 1:
                current_count += 1
                max_count = max(max_count, current_count)
            else:
                current_count = 0

        return max_count


# ============ 测试代码 ============

def test_find_max_consecutive_ones():
    """
    测试最大连续 1 的个数函数
    """
    solution = Solution()

    test_cases = [
        ([1, 1, 0, 1, 1, 1], 3),
        ([1, 0, 1, 1, 0, 1, 1], 2),
        ([], 0),
        ([0, 0, 0], 0),
        ([1, 1, 1], 3),
        ([0, 1, 0, 1, 0, 1], 1),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.findMaxConsecutiveOnes(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_find_max_consecutive_ones()
