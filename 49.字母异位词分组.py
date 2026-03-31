"""
LeetCode Hot 100 - 第49题
题目：字母异位词分组
描述：
    给你一个字符串数组，请你将字母异位词组合在一起。
    可以按任意顺序返回结果列表。
    字母异位词是由重新排列源单词的字母得到的一个新单词，
    所有源单词中的字母通常恰好只用一次。

示例：
    输入：strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    输出：[["bat"],["nat","tan"],["ate","eat","tea"]]

    输入：strs = [""]
    输出：[[""]]

    输入：strs = ["a"]
    输出：[["a"]]

解题思路：
    方法一：排序
        对每个字符串进行排序，排序后的字符串作为 key
        相同 key 的字符串是字母异位词

    方法二：计数 - O(n * k)
        统计每个字符串中每个字母的出现次数
        使用字符计数的数字字符串作为 key

时间复杂度：O(n * k * log(k)) - k 是字符串的平均长度（排序法）
空间复杂度：O(n * k)
"""

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs):
        """
        字母异位词分组

        Args:
            strs: List[str] - 字符串数组

        Returns:
            List[List[str]] - 分组后的字母异位词
        """
        # 使用字典，key 是排序后的字符串，value 是字母异位词列表
        groups = defaultdict(list)

        for s in strs:
            # 对字符串进行排序
            sorted_s = ''.join(sorted(s))
            # 添加到对应的组
            groups[sorted_s].append(s)

        return list(groups.values())


# = ============ 测试代码 = ============

def test_group_anagrams():
    """测试字母异位词分组函数"""
    solution = Solution()

    test_cases = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], 3),
        ([""], 1),
        (["a"], 1),
        (["abc", "bca", "cab", "def", "fed"], 2),
        (["", ""], 1),
    ]

    for i, (strs, expected_count) in enumerate(test_cases):
        result = solution.groupAnagrams(strs)
        print(f"测试{i + 1}: strs = {strs}")
        print(f"  分组结果: {result}")
        print(f"  分组数量: {len(result)} (期望: {expected_count})")
        print(f"  {'✓ 通过' if len(result) == expected_count else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_group_anagrams()
