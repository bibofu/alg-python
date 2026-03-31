"""
LeetCode Hot 100 - 第14题
题目：最长公共前缀
描述：
    编写一个函数来查找字符串数组中的最长公共前缀。
    如果不存在公共前缀，返回空字符串 ""。

示例：
    输入：strs = ["flower","flow","flight"]
    输出："fl"

    输入：strs = ["dog","racecar","car"]
    输出：""
    解释：输入字符串不存在公共前缀。

解题思路：
    方法一：横向扫描 - O(m * n)
        依次比较每个字符串的每个字符

    方法二：纵向扫描 - O(m * n)
        同时从左到右比较所有字符串的字符

时间复杂度：O(m * n) - m 是字符串数量，n 是最短字符串长度
空间复杂度：O(1)
"""


class Solution:
    def longestCommonPrefix(self, strs):
        """
        最长公共前缀（纵向扫描）

        Args:
            strs: List[str] - 字符串数组

        Returns:
            str - 最长公共前缀
        """
        if not strs:
            return ""

        # 以第一个字符串为基准
        for i, char in enumerate(strs[0]):
            # 检查其他字符串的对应位置
            for s in strs[1:]:
                # 如果超出范围或字符不匹配，返回前缀
                if i >= len(s) or s[i] != char:
                    return strs[0][:i]

        # 第一个字符串就是公共前缀
        return strs[0]


# ============ 测试代码 ============

def test_longest_common_prefix():
    """
    测试最长公共前缀函数
    """
    solution = Solution()

    test_cases = [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["", "abc"], ""),
        (["a"], "a"),
        (["ab", "a"], "a"),
        (["abc", "abc", "abc"], "abc"),
    ]

    for i, (strs, expected) in enumerate(test_cases):
        result = solution.longestCommonPrefix(strs)
        print(f"测试{i + 1}: strs = {strs}")
        print(f"  期望: '{expected}', 结果: '{result}'")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_longest_common_prefix()
