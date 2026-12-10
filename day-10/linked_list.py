"""Day 10: Linked List（链表）

实现一个单向链表：节点只知道自己的值和下一个节点，
支持尾部追加、查找、删除和原地反转。
"""


class Node:
    """One link in the list: a value and the next node (or None)."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def remove(self, value):
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def reverse(self):
        previous = None
        current = self.head
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        self.head = previous

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


def main():
    linked = LinkedList()
    for value in [1, 2, 3]:
        linked.append(value)
    print("list:   ", linked.to_list())
    linked.reverse()
    print("reversed:", linked.to_list())


if __name__ == "__main__":
    # 自测
    empty = LinkedList()
    assert empty.to_list() == []
    assert empty.find(1) is False
    assert empty.remove(1) is False
    linked = LinkedList()
    linked.append(1)
    linked.append(2)
    linked.append(3)
    assert linked.to_list() == [1, 2, 3]
    assert linked.find(2) is True
    assert linked.find(9) is False
    assert linked.remove(2) is True
    assert linked.to_list() == [1, 3]
    assert linked.remove(9) is False
    assert linked.remove(1) is True
    assert linked.to_list() == [3]
    linked.append(4)
    linked.append(5)
    linked.reverse()
    assert linked.to_list() == [5, 4, 3]
    print("All tests passed.")
    main()
