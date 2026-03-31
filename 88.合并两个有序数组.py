"""
LeetCode Hot 100 - 第88题
题目：合并两个有序数组
描述：
    给你两个按非递减顺序排列的整数数组 nums1 和 nums2，
    另有两个整数 m 和 n，分别表示 nums1 和 nums2 中的元素数目。
    请你合并 nums2 到 nums1 中，使合并后的数组同样按非递减顺序排列。
    注意：最终，合并后数组不应由函数返回，而是存储在数组 nums1 中。

示例：
    输入：nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
    输出：[1,2,2,3,5,6]

    输入：nums1 = [1], m = 1, nums2 = [], n = 0
    输出：[1]

解题思路：
    方法：从后往前合并 - O(m + n)
        从后往前合并，避免覆盖 nums1 中还未处理的元素
        使用三个指针：i、j、k
        - i：指向 nums1 的末尾
        - j：指向 nums2 的末尾
        - k：指向合并后的末尾

时间复杂度：O(m + n)
空间复杂度：O(1)
"""


class Solution:
    def merge(self, nums1, m, nums2, n):
        """
        合并两个有序数组（从后往前合并）

        Args:
            nums1: List[int] - 第一个数组，容量为 m + n
            m: int - nums1 中的有效元素数
            nums2: List[int] - 第二个数组
            n: int - nums2 中的元素数
        """
        # 三个指针
        i = m - 1  # nums1 的末尾
        j = n - 1  # nums2 的末尾
        k = m + n - 1  # 合并后的末尾

        # 从后往前合并
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

        # 如果 nums2 还有剩余元素，复制到 nums1
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1


# ============ 测试代码 ============

def test_merge():
    """测试合并两个有序数组函数"""
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6]),
        ([1], 1, [], 0, [1]),
        ([0], 0, [1], 1, [1]),
        ([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3, [1, 2, 3, 4, 5, 6]),
    ]

    for i, (nums1, m, nums2, n, expected) in enumerate(test_cases):
        # 复制 nums1，因为函数会修改原数组
        nums1_copy = nums1[:]
        solution.merge(nums1_copy, m, nums2, n)
        print(f"测试{i + 1}: nums1 = {nums1}, m = {m}, nums2 = {nums2}, n = {n}")
        print(f"  期望: {expected}, {nums1_copy}")
        print(f"  {'✓ 通过' if nums1_copy == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_merge()
