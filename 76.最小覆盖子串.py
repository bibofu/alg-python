"""
LeetCode Hot 100 - 第76题
题目：最小覆盖子串
描述：
    给你一个字符串 s、一个字符串 t。请在 s 中找出包含 t 所有字符的最小子串。
    如果 s 中不存在包含 t 所有字符的子串，则返回空字符串 ""。
    对于 s 中重复的子串，满足条件的子串中，每个字符的出现次数必须 >= t 中该字符的出现次数。
    如果存在多个满足条件的子串，返回长度最短的一个。如果有多个长度相同的，返回最左边的。

示例：
    输入：s = "ADOBECODEBANC", t = "ABC"
    输出："BANC"
    解释：最小覆盖子串 "BANC" 包含字符串 "ABC" 的所有字符。

    输入：：s = "a", t = "a"
    输出："a"

    输入：s = "a", t = "aa"
    输出：""

解题思路：
    方法：滑动窗口 - O(n + m)
        1. 使用哈希表 need 记录 t 中每个字符需要出现的次数
        2. 使用滑动窗口 [left, right] 在 s 中寻找最小覆盖子串
        3. 维护一个变量 valid 记录已经满足条件的字符种类数
        4. 当 valid == need 中字符的种类数时，尝试收缩左边界

时间复杂度：O(n + m) - n 和 m 分别是 s 和 t 的长度
空间复杂度：O(字符集大小)
"""

from collections import defaultdict


class Solution:
    def minWindow(self, s, t):
        """
        最小覆盖子串（滑动窗口）

        Args:
            s: str - 源字符串
            t: str - 目标字符串

        Returns:
            str - 最小覆盖子串
        """
        if not s or not t or len(t) > len(s):
            return ""

        # 需要的字符及其次数
        need = defaultdict(int)
        for char in t:
            need[char] += 1

        # 当前窗口中的字符及其次数
        window = defaultdict(int)

        # 已经满足条件的字符种类数
        valid = 0

        # 记录最小覆盖子串的起始位置和长度
        start = 0
        min_len = float('inf')

        # 左右指针
        left, right = 0, 0

        while right < len(s):
            # 右移窗口
            char = s[right]
            right += 1

            # 更新窗口中的字符计数
            if char in need:
                window[char] += 1
                # 如果当前字符的数量已经满足需要
                if window[char] == need[char]:
                    valid += 1

            # 当所有字符都满足条件时，尝试收缩左边界
            while valid == len(need):
                # 更新最小覆盖子串
                if right - left < min_len:
                    min_len = right - left
                    start = left

                # 左移窗口
                char = s[left]
                left += 1

                # 更新窗口中的字符计数
                if char in need:
                    # 如果移除的字符使得窗口中该字符的数量小于需要的数量
                    if window[char] == need[char]:
                        valid -= 1
                    window[char] -= 1

        return s[start:start + min_len] if min_len != float('inf') else ""


# = ============ 测试代码 = ============

def test_min_window():
    """测试最小覆盖子串函数"""
    solution = Solution()

    test_cases = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
        ("a", "b", ""),
        ("ab", "b", "b"),
        ("ab", "a", "a"),
        ("abc", "ac", "abc"),
        ("aab", "ab", "ab"),
    ]

    for i, (s, t, expected) in enumerate(test_cases):
        result = solution.minWindow(s, t)
        print(f"测试{i + 1}: s = '{s}', t = '{t}'")
        print(f"  期望: '{expected}', 结果: '{result}'")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_min_window()
