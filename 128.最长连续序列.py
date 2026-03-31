"""
LeetCode Hot 100 - 第128题
题目：最长连续序列
描述：
    给定一个未排序的整数数组 nums，找出数字连续的最长序列的长度。
    要求算法的时间复杂度为 O(n)。

示例：
    输入：nums = [100,4,200,1,3,2]
    输出：4
    解释：最长数字连续序列是 [1, 2, 3, 4]。它的长度为 4。

    输入：nums = [0,3,7,2,5,8,4,1,9,6]
    输出：10
    解释：最长数字连续序列是 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]。它的长度为 10。

解题思路：
    方法一：暴力枚举 - O(n^2)
        对每个数，尝试向后查找连续的数

    方法二：排序 - O(n log n)
        排序后遍历，查找连续的数

    方法三：哈希表 - O(n) 【推荐】
        1. 将所有数存入哈希表（集合）
        2. 对于每个数 num，如果 num - 1 不在集合中，说明 num 是序列的起点
        3. 从起点开始，向后查找连续的数，记录长度

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def longestConsecutive(self, nums):
        """
        最长连续序列（哈希表）

        Args:
            nums: List[int] - 整数数组

        Returns:
            int - 最长连续序列的长度
        """
        if not nums:
            return 0

        # 将数组转换为集合，方便快速查找
        num_set = set(nums)

        max_length = 0

        for num in num_set:
            # 如果 num - 1 不在集合中，说明 num 是序列的起点
            if num - 1 not in num_set:
                # 从起点开始，向后查找连续的数
                current_num = num
                current_length = 1

                while current_num + 1 in num_set:
                    current_num += 1
                    current_length += 1

                # 更新最大长度
                max_length = max(max_length, current_length)

        return max_length


# = ============ 测试代码 = ============

def test_longest_consecutive():
    """测试最长连续序列函数"""
    solution = Solution()

    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 1, 9, 6], 10),
        ([], 0),
        ([1], 1),
        ([1, 2, 0, 1], 3),
        ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
        ([1, 3, 5, 7], 1),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.longestConsecutive(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_longest_consecutive()
