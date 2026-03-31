"""
LeetCode Hot 100 - 第146题
题目：LRU缓存机制
描述：
    请你设计并实现一个满足 LRU (最近最少使用) 缓存约束的数据结构。
    实现 LRUCache 类：
        - LRUCache(int capacity) 以正整数容量 capacity 初始化 LRU 缓存
        - int get(int key) 如果关键字 key 存在于缓存中，则返回关键字的值，否则返回 -1。
        - void put(int key, int value) 如果关键字 key 已经存在，则变更其数据值 value ；
          如果不存在，则向缓存中插入该组关键字-值。
          当缓存容量达到上限时，它应该在写入新数据之前删除最久未使用的数据值，
          从而为新的数据值留出空间。

示例：
    输入
    "LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    输出
    [null, null, null, 1, null, -1, null, -1, 3, 4]

解题思路：
    使用哈希表 + 双向链表：
    - 哈希表：O(1) 时间查找
    - 双向链表：O(1) 时间添加/删除节点

    get 操作：将节点移到链表头部
    put 操作：添加或更新节点，移到头部，如果超容删除尾部节点

时间复杂度：O(1)
空间复杂度：O(capacity)
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        """
        LRU 缓存
        """
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        """
        获取 key 对应的值

        Args:
            key: int - 键

        Returns:
            int - 值，如果不存在返回 -1
        """
        if key not in self.cache:
            return -1
        # 将键值对移到末尾（表示最近使用）
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        """
        插入或更新键值对

        Args:
            key: int - 键
            value: int - 值
        """
        # 如果键已存在，更新值并移到末尾
        if key in self.cache:
            self.cache.move_to_end(key)
        # 插入或更新键值对
        self.cache[key] = value
        # 如果超过容量，删除最久未使用的（第一个）
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# = ============ 测试代码 = ============

def test_lru_cache():
    """
    测试 LRU 缓存函数
    """
    # 测试用例 1
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    print(f"测试1: get(1) = {cache.get(1)}, 期望: 1, {'✓ 通过' if cache.get(1) == 1 else '✗ 失败'}")
    cache.put(3, 3)
    print(f"测试2: get(2) = {cache.get(2)}, 期望: -1, {'✓ 通过' if cache.get(2) == -1 else '✗ 失败'}")
    cache.put(4, 4)
    print(f"测试3: get(1) = {cache.get(1)}, 期望: -1, {'✓ 通过' if cache.get(1) == -1 else '✗ 失败'}")
    print(f"测试4: get(3) = {cache.get(3)}, 期望: 3, {'✓ 通过' if cache.get(3) == 3 else '✗ 失败'}")
    print(f"测试5: get(4) = {cache.get(4)}, 期望: 4, {'✓ 通过' if cache.get(4) == 4 else '✗ 失败'}")


if __name__ == "__main__":
    test_lru_cache()
