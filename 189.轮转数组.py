"""
LeetCode Hot 100 - 第189题
题目：轮转数组
描述：
    给你一个数组，将数组中的元素向右轮转 k 个位置。

示例：
    输入：nums = [1,2,3,4,5,6,7], k = 3
    输出：[5,6,7,1,2,3,4]

    输入：nums = [-1,-100,3,99], k = 2
    输出：[3,99,-1,-100]

解题思路：
    方法一：反转数组 - O(n)
        1. 反转整个数组
        2. 反转前 k 个元素
        3. 反转剩余元素

    方法二：环形替换 - O(n)
        逐个元素移动到正确位置

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def rotate(self, nums, k):
        """
        轮转数组（反转法）

        Args:
            nums: List[int] - 整数数组
            k: int - 轮转位置数
        """
        if not nums:
            return

        n = len(nums)
        k = k % n  # k 可能大于 n

        # 1. 反转整个数组
        self.reverse(nums, 0, n - 1)
        # 2. 反转前 k 个元素
        self.reverse(nums, 0, k - 1)
        # 3. 反转剩余元素
        self.reverse(nums, k, n - 1)

    def reverse(self, nums, left, right):
        """
        反转数组的指定范围

        Args:
            nums: List[int] - 整数数组
            left: int - 左边界
            right: int - 右边界
        """
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


# ============ 测试代码 ============

def test_rotate():
    """测试轮转数组函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]),
        ([-1, -100, 3, 99], 2, [3, 99, -1, -100]),
        ([1, 2, 3], 1, [3, 1, 2]),
        ([1], 1, [1]),
        ([], 1, []),
    ]

    for i, (nums, k, expected) in enumerate(test_cases):
        # 复制 nums，因为函数会修改原数组
        nums = nums[:]
        solution.rotate(nums, k)
        print(f"测试{i + 1}: nums = {nums_copy}, k = {k}")
        print(f"  期望: {expected}, 结果: {nums}")
        print(f"  {'✓ 通过' if nums == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_rotate()
