"""
LeetCode Hot 100 - 第11题
题目：盛最多水的容器
描述：
    给定一个长度为 n 的整数数组 height。
    有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i])。
    找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。
    返回容器可以储存的最大水量。

    容器容纳的水量 = min(height[left], height[right]) * (right - left)

示例：
    输入：[1,8,6,2,5,4,8,3,7]
    输出：49
    解释：图中垂直线代表输入数组 [1,8,6,2,5,4,8,3,7]。
         在此情况下，容器能够容纳水（表示为蓝色部分）的最大值为 49。

解题思路：
    方法一：暴力枚举 - O(n^2)
        双重循环，枚举所有可能的左右边界

    方法二：双指针 - O(n) 【推荐】
        使用双指针 left 和 right，分别指向数组的两端
        计算当前容器的水量，并更新最大值
        移动指针：每次移动高度较小的那一边
        原因：容器的容量由较短的那条线决定，移动较长的一边只会使宽度减小，容量不会增加

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:
    def maxArea(self, height):
        """
        盛最多水的容器

        Args:
            height: List[int] - 高度数组

        Returns:
            int - 最大水量
        """
        left, right = 0, len(height) - 1
        max_water = 0

        while left < right:
            # 计算当前容器的水量
            # 容量 = min(height[left], height[right]) * (right - left)
            width = right - left
            h = min(height[left], height[right])
            current_water = h * width

            # 更新最大水量
            max_water = max(max_water, current_water)

            # 移动高度较小的那一边
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


# = ============ 测试代码 = ============

def test_max_area():
    """测试盛最多水的容器函数"""
    solution = Solution()

    test_cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1),
        ([4, 3, 2, 1, 4], 16),
        ([1, 2, 1], 2),
        ([1, 2, 4, 3], 4),
        ([2, 3, 4, 5, 18, 17, 6], 17 * 5),  # height[4]=18, height[5]=17, width=1 -> 17
    ]

    for i, (height, expected) in enumerate(test_cases):
        result = solution.maxArea(height)
        print(f"测试{i + 1}: height = {height}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_max_area()
