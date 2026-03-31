"""
LeetCode Hot 100 - 第84题
题目：柱状图中最大的矩形
描述：
    给定 n 个非负整数，用来表示柱状图中各个柱子的高度。
    每个柱子彼此相邻，且宽度为 1 。
    求在该柱状图中，能够勾勒出来的矩形的最大面积。

示例：
    输入：heights = [2,1,5,6,2,3]
    输出：10
    解释：最大的矩形为图中红色区域，面积为 10

    输入：heights = [2,4]
    输出：4

解题思路：
    方法一：暴力枚举 - O(n^2)
        枚举所有可能的矩形

    方法二：单调栈 - O(n)
        使用单调递增栈，维护一个存储柱子下标的栈
        当遇到比栈顶高度小的柱子时，弹出栈顶并计算面积

    方法三：动态规划 - O(n)
        维护 left_bound 和 right_bound 数组

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def largestRectangleArea(self, heights):
        """
        柱状图中最大的矩形（单调栈）

        Args:
            heights: List[int] - 柱子高度数组

        Returns:
            int - 最大矩形面积
        """
        if not heights:
            return 0

        # 添加一个高度为 0 的柱子，确保最后所有柱子都会被处理
        heights.append(0)
        stack = []  # 单调递增栈，存储柱子下标
        max_area = 0

        for i, height in enumerate(heights):
            # 当当前高度小于栈顶高度时，弹出栈顶并计算面积
            while stack and heights[stack[-1]] > height:
                # 弹出栈顶
                top = stack.pop()
                # 计算以栈顶为高的矩形面积
                # 宽度 = 当前下标 - 新栈顶下标 - 1
                # 如果栈为空，宽度 = 当前下标
                width = i if not stack else i - stack[-1] - 1
                area = heights[top] * width
                max_area = max(max_area, area)
            stack.append(i)

        return max_area


# = ============ 测试代码 = ============

def test_largest_rectangle_area():
    """
    测试柱状图中最大的矩形函数
    """
    solution = Solution()

    test_cases = [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
        ([], 0),
        ([1], 1),
        ([2, 1, 2], 3),
        ([5, 4, 3, 2, 1], 9),
        ([1, 2, 3, 4, 5], 9),
    ]

    for i, (heights, expected) in enumerate(test_cases):
        # 复制 heights，因为函数会修改原数组
        heights_copy = heights[:]
        result = solution.largestRectangleArea(heights_copy)
        print(f"测试{i + 1}: heights = {heights}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_largest_rectangle_area()
