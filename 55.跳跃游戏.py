"""
LeetCode Hot 100 - 第55题
题目：跳跃游戏
描述：
    给你一个非负整数数组 nums，你最初位于数组的第一个下标。
    数组中的每个元素代表你在该位置可以跳跃的最大长度。
    判断你是否能够到达最后一个下标。

示例：
    输入：nums = [2,3,1,1,4]
    输出：true
    解释：可以先跳 1 步，从下标 0 到达下标 1，然后再从下标 1 跳 3 步到达最后一个下标。

    输入：nums = [3,2,1,0,4]
    输出：false
    解释：无论怎样，总会到达下标为 3 的位置。但该下标的最大跳跃长度是 0，
         所以永远无法到达最后一个下标。

解题思路：
    方法一：贪心 - O(n) 【推荐】
        维护当前能到达的最远位置 max_reach
        遍历数组，如果当前位置 i <= max_reach，说明可以到达当前位置
        更新 max_reach = max(max_reach, i + nums[i])
        如果 max_reach >= n - 1，说明可以到达最后一个位置

    方法二：动态规划 - O(n^2)
        dp[i] 表示是否可以到达位置 i

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def canJump(self, nums):
        """
        跳跃游戏（贪心算法）

        Args:
            nums: List[int] - 跳跃数组

        Returns:
            bool - 是否可以到达最后一个下标
        """
        if not nums:
            return False

        # 当前能到达的最远位置
        max_reach = 0
        n = len(nums)

        for i in range(n):
            # 如果当前位置超过了能到达的最远位置，说明无法继续
            if i > max_reach:
                return False

            # 更新能到达的最远位置
            max_reach = max(max_reach, i + nums[i])

            # 如果已经可以到达最后一个位置
            if max_reach >= n - 1:
                return True

        return True


# = ============ 测试代码 = ============

def test_can_jump():
    """测试跳跃游戏函数"""
    solution = Solution()

    test_cases = [
        ([2, 3, 1, 1, 4], True),
        ([3, 2, 1, 0, 4], False),
        ([0], True),
        ([1], True),
        ([1, 0], True),
        ([0, 1], False),
        ([2, 0, 0], True),
        ([2, 0, 1], False),
    ]

    for i, (nums, expected) in enumerate(test_cases):
        result = solution.canJump(nums)
        print(f"测试{i + 1}: nums = {nums}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_can_jump()
