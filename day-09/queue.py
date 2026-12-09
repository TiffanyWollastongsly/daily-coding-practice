"""Day 9: Queue（队列）

用两个栈实现一个队列：先进先出。

做法：入队压入 in 栈；出队时如果 out 栈为空，
就把 in 栈全部倒进 out 栈再弹出栈顶，
这样最先入队的元素总是最先出来。
"""


class Queue:
    """A first-in-first-out queue built from two stacks."""

    def __init__(self):
        self._in = []
        self._out = []

    def enqueue(self, value):
        self._in.append(value)

    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("dequeue from empty queue")
        return self._out.pop()

    def peek(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("peek at empty queue")
        return self._out[-1]

    def is_empty(self):
        return not self._in and not self._out

    def __len__(self):
        return len(self._in) + len(self._out)


def main():
    queue = Queue()
    for value in [1, 2, 3]:
        queue.enqueue(value)
    print("peek:", queue.peek())
    print("dequeue:", queue.dequeue(), queue.dequeue(), queue.dequeue())
    print("empty:", queue.is_empty())


if __name__ == "__main__":
    # 自测
    q = Queue()
    assert q.is_empty() is True
    assert len(q) == 0
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3
    assert q.peek() == 1
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    q.enqueue(4)
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.is_empty() is True
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise")
    q2 = Queue()
    for value in range(5):
        q2.enqueue(value)
    assert [q2.dequeue() for _ in range(5)] == [0, 1, 2, 3, 4]
    print("All tests passed.")
    main()
