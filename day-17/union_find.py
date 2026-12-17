"""Day 17: Union-Find（并查集）

并查集管理一组互不相交的集合，支持两个操作：
把两个元素所在的集合合并（union），
判断两个元素是否在同一个集合（connected）。
每个集合用一个根节点代表，find 沿父指针找到根。
"""


class UnionFind:
    """Disjoint-set union with path compression."""

    def __init__(self, size):
        self._parent = list(range(size))
        self._count = size

    def find(self, item):
        root = item
        while self._parent[root] != root:
            root = self._parent[root]
        while self._parent[item] != root:
            self._parent[item], item = root, self._parent[item]
        return root

    def union(self, first, second):
        first_root = self.find(first)
        second_root = self.find(second)
        if first_root == second_root:
            return False
        self._parent[second_root] = first_root
        self._count -= 1
        return True

    def connected(self, first, second):
        return self.find(first) == self.find(second)

    def count(self):
        """Number of separate sets remaining."""
        return self._count


def main():
    groups = UnionFind(5)
    groups.union(0, 1)
    groups.union(1, 2)
    groups.union(3, 4)
    print("0 and 2 connected:", groups.connected(0, 2))
    print("0 and 3 connected:", groups.connected(0, 3))
    print("sets left:", groups.count())


if __name__ == "__main__":
    # 自测
    groups = UnionFind(5)
    assert groups.count() == 5
    assert groups.connected(0, 1) is False
    assert groups.union(0, 1) is True
    assert groups.connected(0, 1) is True
    assert groups.union(0, 1) is False
    assert groups.count() == 4
    groups.union(1, 2)
    assert groups.connected(0, 2) is True
    assert groups.connected(0, 3) is False
    groups.union(3, 4)
    assert groups.count() == 2
    groups.union(2, 4)
    assert groups.connected(0, 4) is True
    assert groups.count() == 1
    single = UnionFind(1)
    assert single.connected(0, 0) is True
    assert single.count() == 1
    print("All tests passed.")
    main()
