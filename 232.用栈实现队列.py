"""
LeetCode Hot 100 - 第232题
题目：用栈实现队列
描述：
    请你仅使用两个栈实现先入先出队列。
    队列应当支持一般队列支持的所有操作（push、pop、peek、empty）。
    实现 MyQueue 类：
        - void push(int x) 将元素 x 推到队列的末尾
        - int pop() 从队列的开头移除并返回元素
        - int peek() 返回队列开头的元素
        - boolean empty() 如果队列为空，返回 true；否则，返回 false

解题思路：
    使用两个栈：一个用于入栈（inStack），一个用于出栈（outStack）
    push 操作：直接推入 inStack
    pop/peek 操作：如果 outStack 为空，将 inStack 的所有元素弹出并推入 outStack
                    然后弹出/返回 outStack 的栈顶

时间复杂度：push O(1)，pop/peek 平均 O(1)
空间复杂度：O(n)
"""

from collections import deque


class MyQueue:
    def __init__(self):
        """
        初始化队列
        """
        self.in_stack = deque()  # 入栈
        self.out_stack = deque()  # 出栈

    def push(self, x: int) -> None:
        """
        将元素 x 推到队列的末尾

        Args:
            x: int - 要推入的元素
        """
        self.in_stack.append(x)

    def pop(self) -> int:
        """
        从队列的开头移除并返回元素

        Returns:
            int - 队列开头的元素
        """
        self._transfer_if_needed()
        return self.out_stack.pop()

    def peek(self) -> int:
        """
        返回队列开头的元素

        Returns:
            int - 队列开头的元素
        """
        self._transfer_if_needed()
        return self.out_stack[-1]

    def empty(self) -> bool:
        """
        如果队列为空，返回 true；否则，返回 false

        Returns:
            bool - 队列是否为空
        """
        return len(self.in_stack) == 0 and len(self.out_stack) == 0

    def _transfer_if_needed(self):
        """
        如果出栈为空，将入栈的所有元素转移出栈
        """
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())


# ============ 测试代码 ============

def test_my_queue():
    """
    测试用栈实现队列
    """
    q = MyQueue()

    print("测试1: 基本操作")
    q.push(1)
    q.push(2)
    print(f"  peek(): {q.peek()}, 期望: 1, {'✓ 通过' if q.peek() == 1 else '✗ 失败'}")
    print(f"  pop(): {q.pop()}, 期望: 1, {'✓ 通过' if q.pop() == 1 else '✗ 失败'}")
    print(f"  empty(): {q.empty()}, 期望: False, {'✓ 通过' if not q.empty() else '✗ 失败'}")
    print()

    print("测试2: 空队列")
    print(f"  empty(): {q.empty()}, 期望: True, {'✓ 通过' if q.empty() else '✗ 失败'}")
    print()

    print("测试3: 连续操作")
    q.push(3)
    q.push(4)
    print(f"  pop(): {q.pop()}, 期望: 2, {'✓ 通过' if q.pop() == 2 else '✗ 失败'}")
    print(f"  pop(): {q.pop()}, 期望: 3, {'✓ 通过' if q.pop() == 3 else '✗ 失败'}")
    print(f"  pop(): {q.pop()}, 期望: 4, {'✓ 通过' if q.pop() == 4 else '✗ 失败'}")
    print(f"  empty(): {q.empty()}, 期望: True, {'✓ 通过' if q.empty() else '✗ 失败'}")


if __name__ == "__main__":
    test_my_queue()
