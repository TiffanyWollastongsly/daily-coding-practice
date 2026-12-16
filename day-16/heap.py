"""Day 16: Heap（堆）

实现一个最小堆：堆顶永远是最小的元素，
用普通列表存一棵完全二叉树——下标 i 的父节点是
(i - 1) // 2，子节点是 2*i + 1 和 2*i + 2。
"""


class MinHeap:
    """A min-heap: the smallest value is always on top."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)
        index = len(self._items) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self._items[parent] <= self._items[index]:
                break
            self._items[parent], self._items[index] = (
                self._items[index], self._items[parent])
            index = parent

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty heap")
        smallest = self._items[0]
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            index = 0
            while True:
                left = 2 * index + 1
                right = left + 1
                smallest_index = index
                if left < len(self._items) and self._items[left] < self._items[smallest_index]:
                    smallest_index = left
                if right < len(self._items) and self._items[right] < self._items[smallest_index]:
                    smallest_index = right
                if smallest_index == index:
                    break
                self._items[index], self._items[smallest_index] = (
                    self._items[smallest_index], self._items[index])
                index = smallest_index
        return smallest

    def peek(self):
        if not self._items:
            raise IndexError("peek at empty heap")
        return self._items[0]

    def __len__(self):
        return len(self._items)


def main():
    heap = MinHeap()
    for value in [5, 2, 9, 1, 5, 6]:
        heap.push(value)
    print("peek:", heap.peek())
    print("sorted:", [heap.pop() for _ in range(len(heap))])


if __name__ == "__main__":
    # 自测
    heap = MinHeap()
    assert len(heap) == 0
    heap.push(3)
    assert heap.peek() == 3
    heap.push(1)
    heap.push(2)
    assert heap.peek() == 1
    assert heap.pop() == 1
    assert heap.pop() == 2
    assert heap.pop() == 3
    assert len(heap) == 0
    try:
        heap.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty heap should raise")
    heap2 = MinHeap()
    for value in [5, 2, 9, 1, 5, 6]:
        heap2.push(value)
    assert [heap2.pop() for _ in range(6)] == [1, 2, 5, 5, 6, 9]
    print("All tests passed.")
    main()
