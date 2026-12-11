"""Day 11: Hash Table（哈希表）

实现一个简单的哈希表：用固定数量的桶存放键值对，
键先取哈希再对桶数取余定位；冲突用链地址法解决，
同一个桶里的键值对挂成一个小列表。
"""


class HashTable:
    """A small hash table with separate chaining."""

    def __init__(self, size=8):
        self._size = size
        self._buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return self._buckets[hash(key) % self._size]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key, default=None):
        for pair in self._bucket(key):
            if pair[0] == key:
                return pair[1]
        return default

    def delete(self, key):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False

    def __contains__(self, key):
        return any(pair[0] == key for pair in self._bucket(key))

    def __len__(self):
        return sum(len(bucket) for bucket in self._buckets)


def main():
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)
    print("apple: ", table.get("apple"))
    print("banana:", table.get("banana"))
    print("cherry:", table.get("cherry", "missing"))
    print("size:  ", len(table))


if __name__ == "__main__":
    # 自测
    table = HashTable()
    assert len(table) == 0
    assert table.get("x") is None
    assert table.get("x", "missing") == "missing"
    table.put("a", 1)
    table.put("b", 2)
    table.put("c", 3)
    assert table.get("a") == 1
    assert table.get("b") == 2
    assert ("a" in table) is True
    assert ("z" in table) is False
    assert len(table) == 3
    table.put("a", 10)
    assert table.get("a") == 10
    assert len(table) == 3
    assert table.delete("b") is True
    assert table.get("b") is None
    assert len(table) == 2
    assert table.delete("b") is False
    small = HashTable(size=1)
    for key in ["one", "two", "three"]:
        small.put(key, len(key))
    assert small.get("one") == 3
    assert small.get("two") == 3
    assert small.get("three") == 5
    assert len(small) == 3
    print("All tests passed.")
    main()
