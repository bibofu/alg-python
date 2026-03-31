"""
LeetCode Hot 100 - 第39题
题目：组合总和
描述：
    给你一个无重复元素的整数数组 candidates 和一个目标整数 target。
    找出 candidates 中可以使数字和为目标数 target 的所有不同组合，
    并以列表形式返回这些组合。你可以按 任意顺序 返回这些组合。
    candidates 中的同一个数字可以无限制重复被选取。
    如果一个数字在 candidates 中出现多次，则选取该数字的次数也受限制。
    两个组合是不同的，如果其中一个组合至少有一个数字与另一个组合的数字不同。

示例：
    输入：candidates = [2,3,6,7], target = 7
    输出：[[2,2,3],[7]]
    解释：2 和 3 可以形成一组候选，2 + 2 + 3 = 7。注意 2 可以使用多次。
         7 也是一个候选，7 = 7。
         仅有这两种组合。

    输入：candidates = [2,3,5], target = 8
    输出：[[2,2,2,2],[2,3,3],[3,5]]

解题思路：
   方法：回溯 - O(n^target/min(candidates))
        排序后进行回溯，使用 start 参数避免重复组合
        如果当前和大于 target，剪枝

时间复杂度：O(n^target/min(candidates))
空间复杂度：O(target/min(candidates)) - 递归栈
"""


class Solution:
    def combinationSum(self, candidates, target):
        """
        组合总和（回溯）

        Args:
            candidates: List[int] - 候选数字数组
            target: int - 目标和

        Returns:
            List[List[int]] - 所有可能的组合
        """
        # 排序以便剪枝
        candidates.sort()
        result = []
        self.backtrack(candidates, target, 0, 0, [], result)
        return result

    def backtrack(self, candidates, target, start, current_sum, current, result):
        """
        回溯生成所有组合

        Args:
            candidates: List[int] - 候选数字数组
            target: int - 目标和
            start: int - 开始索引（避免重复组合）
            current_sum: int - 当前和
            current: List[int] - 当前组合
            result: List[List[int]] - 结果列表
        """
        # 如果当前和等于目标和，将当前组合加入结果
        if current_sum == target:
            result.append(current[:])
            return

        # 如果当前和大于目标和，剪枝
        if current_sum > target:
            return

        # 从 start 开始，避免重复组合
        for i in range(start, len(candidates)):
            # 选择当前数字，继续递归
            current.append(candidates[i])
            # 注意：这里传入 i 而不是 i+1，因为同一个数字可以重复使用
            self.backtrack(candidates, target, i, current_sum + candidates[i], current, result)
            # 回溯，移除当前数字
            current.pop()


# = ============ 测试代码 = ============

def test_combination_sum():
    """
    测试组合总和函数
    """
    solution = Solution()

    test_cases = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
        ([1], 1, [[1]]),
    ]

    for i, (candidates, target, expected) in enumerate(test_cases):
        result = solution.combinationSum(candidates, target)
        print(f"测试{i + 1}: candidates = {candidates}, target = {target}")
        print(f"  结果: {result}")
        print(f"  期望: {expected}")
        print(f"  {'✓ 通过' if sorted(result) == sorted(expected) else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_combination_sum()
