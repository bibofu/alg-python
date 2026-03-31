"""
LeetCode Hot 100 - 第4题
题目：寻找两个正序数组的中位数
描述：
    给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。
    请你找出并返回这两个正序数组的 中位数。
    算法的时间复杂度应该为 O(log (m+n))。

示例：
    输入：nums1 = [1,3], nums2 = [2]
    输出：2.00000
    解释：合并数组 = [1,2,3] ，中位数 2

    输入：nums1 = [1,2], nums2 = [3,4]
    输出：2.50000
    解释：合并数组 = [1,2,3,4] ，中位数 (2 + 3) / 2 = 2.5

解题思路：
    方法一：合并 - O(m + n)
        合并两个有序数组，找到中位数

    方法二：二分查找 - O(log(min(m, n))) 【推荐】
        在较短的数组上进行二分查找
        找到分割点，使得左边元素等于右边元素

时间复杂度：O(log(min(m, n)))
空间复杂度：O(1)
"""


class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        """
        寻找两个正序数组的中位数（二分查找）

        Args:
            nums1: List[int] - 第一个有序数组
            nums2: List[int] - 第二个有序数组

        Returns:
            float - 中位数
        """
        # 确保 nums1 是较短的数组
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        left, right = 0, m

        while left <= right:
            # nums1 的分割点
            i = (left + right) // 2
            # nums2 的分割点
            j = (m + n + 1) // 2 - i

            # 处理边界情况
            nums1_left_max = float('-inf') if i == 0 else nums1[i - 1]
            nums1_right_min = float('inf') if i == m else nums1[i]
            nums2_left_max = float('-inf') if j == 0 else nums2[j - 1]
            nums2_right_min = float('inf') if j == n else nums2[j]

            # 找到正确的分割点
            if nums1_left_max <= nums2_right_min and nums2_left_max <= nums1_right_min:
                # 总数为奇数
                if (m + n) % 2 == 1:
                    return max(nums1_left_max, nums2_left_max)
                # 总数为偶数
                else:
                    return (max(nums1_left_max, nums2_left_max) + min(nums1_right_min, nums2_right_min)) / 2
            # nums1 的分割点太靠右
            elif nums1_left_max > nums2_right_min:
                right = i - 1
            # nums1 的分割点太靠左
            else:
                left = i + 1

        return 0.0


# ============ 测试代码 ============

def test_find_median_sorted_arrays():
    """测试寻找两个正序数组的中位数函数"""
    solution = Solution()

    test_cases = [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([0, 0], [0, 0], 0.0),
    ]

    for i, (nums1, nums2, expected) in enumerate(test_cases):
        result = solution.findMedianSortedArrays(nums1, nums2)
        print(f"测试{i + 1}: nums1 = {nums1}, nums2 = {nums2}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if abs(result - expected) < 1e-5 else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_find_median_sorted_arrays()
