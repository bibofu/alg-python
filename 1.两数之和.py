"""
LeetCode Hot 100 - 第1题
题目：两数之和
描述：
    给定一个整数数组 nums 和一个整数目标值 target，
    请你在该数组中找出和为目标值 target 的那 两个 整数，并返回它们的数组下标。
    你可以假设每种输入只会对应一个答案。但是，数组中同一个元素在答案里不能重复出现。
    你可以按任意顺序返回答案。

示例：
    输入：nums = [2,7,11,15], target = 9
    输出：[0,1]
    解释：因为 nums[0] + nums[1] == 9 ，返回 [0, 1] 。

解题思路：
    方法一：暴力枚举 - O(n^2)
        双重循环，枚举所有可能的数对

    方法二：哈希表 - O(n) 【推荐】
        使用哈希表存储 {数值: 下标}
        遍历数组时，检查 target - num 是否在哈希表中
        这样可以在一次遍历中完成查找

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def twoSum(self, nums, target):
        """
        两数之和

        Args:
            nums: List[int] - 整数数组
            target: int - 目标值

        Returns:
            List[int] - 两个数的下标
        """
        # 创建哈希表，存储 {数值: 下标}
        num_to_index = {}

        for i, num in enumerate(nums):
            # 计算需要找的另一个数
            complement = target - num

            # 如果这个数已经在哈希表中，说明找到了答案
            if complement in num_to_index:
                return [num_to_index[complement], i]

            # 否则，将当前数存入哈希表
            num_to_index[num] = i

        # 题目保证一定有解，这里返回空列表
        return []


# ============ 测试代码 ============

def test_two_sum():
    """
    测试两数之和函数
    """
    solution = Solution()

    # 测试用例 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = solution.twoSum(nums1, target1)
    print(f"测试1: nums={nums1}, target={target1}")
    print(f"结果: {result1}")
    print(f"验证: nums[{result1[0]}] + nums[{result1[1]}] = {nums1[result1[0]]} + {nums1[result1[1]]} = {nums1[result1[0]] + nums1[result1[1]]}")
    print()

    # 测试用例 2
    nums2 = [3, 2, 4]
    target2 = 6
    result2 = solution.twoSum(nums2, target2)
    print(f"测试2: nums={nums2}, target={target2}")
    print(f"结果: {result2}")
    print(f"验证: nums[{result2[0]}] + nums[{result2[1]}] = {nums2[result2[0]]} + {nums2[result2[1]]} = {nums2[result2[0]] + nums2[result2[1]]}")
    print()

    # 测试用例 3
    nums3 = [3, 3]
    target3 = 6
    result3 = solution.twoSum(nums3, target3)
    print(f"测试3: nums={nums3}, target={target3}")
    print(f"结果: {result3}")
    print(f"验证: nums[{result3[0]}] + nums[{result3[1]}] = {nums3[result3[0]]} + {nums3[result3[1]]} = {nums3[result3[0]] + nums3[result3[1]]}")
    print()


if __name__ == "__main__":
    test_two_sum()
