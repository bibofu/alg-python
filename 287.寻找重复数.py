"""
LeetCode Hot 100 - 第287题
题目：寻找重复数
描述：
    给定一个包含 n + 1 个整数的数组 nums，其数字都在 [1, n] 范围内（包括 1 和 n），
    可知至少存在一个重复的整数。
    假设 nums 只有一个重复的整数，找出这个重复的数。
    你设计的解决方案必须不修改数组 nums 且只使用常量级 O(1) 的额外空间。

示例：
    输入：nums = [1,3,4,2,2]
    输出：2

    输入：nums = [3,1,3,4,2]
    输出：3

解题思路：
    方法一：哈希表 - O(n)
        统计每个元素出现的次数

    方法二：排序 - O(n log n)
        排序后查找相邻的相同元素

    方法三：快慢指针 - O(n) 【推荐】
        将数组视为链表，nums[i] 表示 i 的下一个节点
        由于数字在 [1, n] 范围内且存在重复，链表中存在环
        使用快慢指针找到环的入口，即为重复数

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def findDuplicate(self, nums):
        """
        寻找重复数（快慢指针）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 重复的数
        """
        # 阶段一：使用快慢指针找到相遇点
        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # 阶段二：一个指针从头开始，另一个从相遇点开始
        # 相遇点即为环的入口（重复数）
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow


# = ============ 测试代码 = ============

def test_find_duplicate():
    """
    测试寻找重复数函数
    """
    solution = Solution()

    test_cases = [
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([1, 1], 1),
        ([1, 2, 3, 4, 5, 6, 7, 8, 8], 8),
        ([2, 2, 2, 2, 2], 2),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.findDuplicate(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_find_duplicate()
