"""
LeetCode Hot 100 - 第621题
题目：任务调度器
描述：
    给你一个用字符数组 tasks 表示的 CPU 需要执行的任务列表，
    其中每个字母代表一种不同种类的任务。
    任务可以按任意顺序执行，并且每个任务都可以在 1 个单位时间内执行完。
    在任何一个单位时间，CPU 可以完成一个任务，或者处于待命状态。
    然而，两个相同种类的任务之间必须有长度为 n 的冷却时间。
    返回完成所有任务所需的最短时间。

示例：
    输入：tasks = ["A","A","A","B","B","B"], n = 2
    输出：8
    解释：A -> B -> (待命) -> A -> B -> (待命) -> A -> B
         本示例中，所有两个相同类型任务之间至少需要 n = 2 个单位时间。

    输入：tasks = ["A","A","A","B","B","B"], n = 0
    输出：6
    解释：只需这样排列任务：A -> A -> A -> B -> B -> B

解题思路：
    方法：数学公式 - O(m) - m 是任务种类数
        统计每个任务的出现次数
        按出现次数排序
        最大出现次数为 max_count
        有 max_count = task_count 个任务具有最大出现次数
        最短时间 = max((max_count - 1) * (n + 1) + task_count, len(tasks))

时间复杂度：O(m)
空间复杂度：O(m)
"""

from collections import Counter


class Solution:
    def leastInterval(self, tasks, n):
        """
        任务调度器（数学公式）

        Args:
            tasks: List[str] - 任务列表
            n: int - 冷却时间

        Returns:
            int - 最短时间
        """
        if not tasks:
            return 0

        # 统计每个任务的出现次数
        task_counts = Counter(tasks).values()

        # 找到最大出现次数
        max_count = max(task_counts)

        # 统计有多少个任务具有最大出现次数
        count_max = sum(1 for count in task_counts if count == max_count)

        # 计算最短时间
        min_time = (max_count - 1) * (n + 1) + count_max

        # 返回最短时间和任务数量的较大值
        return max(min_time, len(tasks))


# ============ 测试代码 ============

def test_least_interval():
    """
    测试任务调度器函数
    """
    solution = Solution()

    test_cases = [
        (["A", "A", "A", "B", "B", "B"], 2, 8),
        (["A", "A", "A", "B", "B", "B"], 0, 6),
        (["A", "A", "A", "A", "A", "B", "B", "B", "C", "C", "D"], 2, 10),
        (["A", "B", "C"], 3, 3),
        (["A", "A", "B", "B"], 2, 4),
    ]

    for i, (tasks, n, expected) in enumerate(test_cases):
        result = solution.leastInterval(tasks, n)
        print(f"测试{i + 1}: tasks = {tasks}, n = {n}")
        print(f"  期望: {expected}, 结果: {result}")
        print(f"  {'✓ 通过' if result == expected else '✗ 失败'}")
        print()


if __name__ == "__main__":
    test_least_interval()
