"""
LeetCode Hot 100 - 第33题
题目：搜索旋转排序数组
描述：
    整数数组 nums 按升序排列，数组中的值互不相同。
    在传递给函数之前，nums 在预先未知的某个下标 k（0 <= k < nums.length）上进行了旋转，
    使数组变为 [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]。
    例如，[0,1,2,4,5,6,7] 在下标 3 处经旋转后可能变为 [4,5,6,7,0,1,2]。
    给你旋转后的数组 nums 和一个整数 target，如果 nums 中存在这个目标值 target，
    则返回它的下标，否则返回 -1。

示例：
    输入：nums = [4,5,6,7,0,1,2], target = 0
    输出：4

    输入：nums = [4,5,6,7,0,1,2], target = 3
    输出：-1

    输入：nums = [1], target = 0
    输出：-1

解题思路：
    方法：二分查找 - O(log n)
        旋转后的数组由两个有序部分组成
        通过二分查找确定 target 在哪个有序部分

时间复杂度：O(log n)
空间复杂度：O(1)
"""


class Solution:
    def search(self, nums, target):
        """
        搜索旋转排序数组（二分查找）

        Args:
            nums: List[int] - 旋转排序数组
            target: int - 目标值

        Returns:
            int - 目标值的下标，如果不存在返回 -1
        """
        if not nums:
            return -1

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            # 找到目标值
            if nums[mid] == target:
                return mid

            # 判断哪个部分是有序的
            if nums[mid] >= nums[left]:
                # 左半部分是有序的
                # 检查 target 是否在左半部分
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                # 右半部分是有序的
                # 检查 target 是否在右半部分
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


# = ============ 测试代码 = ============

def test_search():
    """
    测试搜索旋转排序数组函数
    """
    solution = Solution()

    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1, 3], 3, 1),
        ([5, 1, 3], 5, 0),
        ([5, 1, 3], 1, 1),
        ([5, 1, 3], 3, 2),
        ([5, 1, 3], 0, -1),
    ]

    for i, (nums, target, expected) in enumerate(test_cases):
        result = solution.search(nums, target)
        print(f"测试{i + 1}: nums = {nums}, target = {target}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f" {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_search()
