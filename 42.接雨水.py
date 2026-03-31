"""
LeetCode Hot 100 - 第42题
题目：接雨水
描述：
    给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，
    计算按此排列的柱子，下雨之后能接多少雨水。

示例：
    输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
    输出：6
    解释：上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，
         在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。

    输入：height = [4,2,0,3,2,5]
    输出：9

解题思路：
    方法一：暴力枚举 - O(n^2)
        对于每个位置，找左边最大值和右边最大值，计算当前位置能接的水量

    方法二：动态规划 - O(n)
        预处理 left_max 和 right_max 数组
        left_max[i] = max(height[i], left_max[i-1])
        right_max[i] = max(height[i], right_max[i+1])

    方法三：双指针 - O(n) 【推荐】
        使用双指针 left 和 right
        维护 left_max 和 right_max
        每次移动较小 max 的那一边

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def trap(self, height):
        """
        接雨水（双指针法）

        Args:
            height: List[int] - 高度数组

        Returns:
            int - 能接的雨水总量
        """
        if not height:
            return 0

        left, right = 0, len(height) - 1
        left_max, right_max = 0, 0
        total_water = 0

        while left < right:
            # 更新左右最大值
            left_max = max(left_max, height[left])
            right_max = max(right_max, height[right])

            # 选择较小的一边进行计算
            if left_max < right_max:
                # 左边的最大值较小，当前位置能接的水量 = left_max - height[left]
                total_water += left_max - height[left]
                left += 1
            else:
                # 右边的最大值较小，当前位置能接的水量 = right_max - height[right]
                total_water += right_max - height[right]
                right -= 1

        return total_water


# = ============ 测试代码 = ============

def test_trap():
    """测试接雨水函数"""
    solution = Solution()

    test_cases = [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([0, 0, 0, 0], 0),
        ([5, 4, 1, 2], 1),
        ([1, 2, 3, 4, 5], 0),
        ([5, 4, 3, 2, 1], 0),
        ([2, 0, 2], 2),
    ]

    for i, (height, expected) in enumerate(test_cases):
        result = solution.trap(height)
        print(f"测试{i + 1}: height = {height}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_trap()
