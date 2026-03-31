"""
LeetCode Hot 100 - 第3题
题目：无重复字符的最长子串
描述：
    给定一个字符串 s，请你找出其中不含有重复字符的最长子串的长度。

示例：
    输入: s = "abcabcbb"
    输出: 3
    解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。

    输入: s = "bbbbbabcabcbb"
    输出: 1
    解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。

    输入: s = "pwwkew"
    输出: 3
    解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。

解题思路：
    方法一：暴力枚举 - O(n^2)
        双重循环，枚举所有可能的子串，检查是否有重复字符

    方法二：滑动窗口（哈希表）- O(n) 【推荐】
        使用滑动窗口 [left, right] 表示当前无重复字符的子串
        使用哈希表记录每个字符最后一次出现的位置
        当遇到重复字符时，将 left 移动到该字符上次出现位置的下一个位置

时间复杂度：O(n)
空间复杂度：O(min(m, n)) - m 是字符集大小，n 是字符串长度
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        无重复字符的最长子串长度

        Args:
            s: str - 输入字符串

        Returns:
            int - 最长子串的长度
        """
        # 哈希表：记录字符最后一次出现的位置
        char_index = {}

        # 滑动窗口的左边界
        left = 0

        # 最长子串的长度
        max_length = 0

        # 遍历字符串
        for right, char in enumerate(s):
            # 如果字符已经在窗口中出现过
            if char in char_index and char_index[char] >= left:
                # 将左边界移动到该字符上次出现位置的下一个位置
                left = char_index[char] + 1

            # 更新字符最后一次出现的位置
            char_index[char] = right

            # 更新最大长度
            max_length = max(max_length, right - left + 1)

        return max_length


# = ============ 测试代码 = ============

def test_length_of_longest_substring():
    """测试无重复字符的最长子串长度函数"""
    solution = Solution()

    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        (" ", 1),
        ("au", 2),
        ("dvdf", 3),
        ("abba", 2),
    ]

    for i, (s, expected) in enumerate(test_cases):
        result = solution.lengthOfLongestSubstring(s)
        print(f"测试{i + 1}: s = '{s}'")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_length_of_longest_substring()
