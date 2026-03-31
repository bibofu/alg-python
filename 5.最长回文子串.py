"""
LeetCode Hot 100 - 第5题
题目：最长回文子串
描述：
    给你一个字符串 s，找到 s 中最长的回文子串。

示例：
    输入：s = "babad"
    输出："bab"
    解释："aba" 同样是符合题意的答案。

    输入：s = "cbbd"
    输出："bb"

    输入：s = "a"
    输出："a"

解题思路：
    方法一：暴力枚举 - O(n^3)
        枚举所有子串，判断是否为回文

    方法二：动态规划 - O(n^2)
        dp[i][j] 表示 s[i:j+1] 是否为回文
        dp[i][j] = (s[i] == s[j]) and (j - i < 2 or dp[i+1][j-1])

    方法三：中心扩散法 - O(n^2) 【推荐】
        以每个字符或字符间隙为中心，向两边扩散寻找回文
        分别处理奇数长度和偶数长度的回文

    方法四：Manacher 算法 - O(n)
        利用回文对称性质，优化中心扩散

时间复杂度：O(n^2) - 中心扩散法
空间复杂度：O(1)
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        最长回文子串

        Args:
            s: str - 输入字符串

        Returns:
            str - 最长回文子串
        """
        if not s or len(s) == 1:
            return s

        # 最长回文子串的起始位置和长度
        start = 0
        max_len = 1

        # 以每个位置为中心进行扩散
        for i in range(len(s)):
            # 奇数长度回文：以当前字符为中心
            len1 = self.expandAroundCenter(s, i, i)
            # 偶数长度回文：以当前字符和下一个字符之间的间隙为中心
            len2 = self.expandAroundCenter(s, i, i + 1)

            # 取较长的回文长度
            current_len = max(len1, len2)

            # 更新最长回文子串
            if current_len > max_len:
                max_len = current_len
                # 计算起始位置
                # 如果是奇数长度，中心是 i，起始位置是 i - (len-1)/2
                # 如果是偶数长度，中心是 i 和 i+1 之间，起始位置是 i - (len-2)/2
                start = i - (current_len - 1) // 2

        return s[start:start + max_len]

    def expandAroundCenter(self, s: str, left: int, right: int) -> int:
        """
        从中心向两边扩散，返回回文长度

        Args:
            s: str - 输入字符串
            left: int - 左边界
            right: int - 右边界

        Returns:
            int - 回文长度
        """
        # 当左右边界字符相等时，继续扩散
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1

        # 返回回文长度（right - left - 1 是因为循环结束时 left 和 right 已经各多走了一步）
        return right - left - 1


# = ============ 测试代码 = ============

def test_longest_palindrome():
    """测试最长回文子串函数"""
    solution = Solution()

    test_cases = [
        ("babad", ["bab", "aba"]),
        ("cbbd", ["bb"]),
        ("a", ["a"]),
        ("ac", ["a", "c"]),
        ("racecar", ["racecar"]),
        ("abacdfgdcaba", ["aba", "aca"]),
        ("", [""]),
        ("abccba", ["abccba"]),
        ("xabay", ["aba"]),
    ]

    for i, (s, expected) in enumerate(test_cases):
        result = solution.longestPalindrome(s)
        print(f"测试{i + 1}: s = '{s}'")
        print(f"  结果: '{result}'")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if result in expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_longest_palindrome()
