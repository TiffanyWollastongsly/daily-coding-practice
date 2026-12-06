"""Day 6: Sorting（排序）

用插入排序把一个数字列表从小到大排好，并与内置 sorted 对照。

插入排序的做法：从左往右，每次把当前元素插入到
前面已排好的部分里合适的位置，就像整理手里的扑克牌。
"""


def insertion_sort(values):
    """Return a new list with the values sorted ascending (insertion sort)."""
    result = list(values)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def main():
    sample = [5, 2, 9, 1, 5, 6]
    print("input: ", sample)
    print("sorted:", insertion_sort(sample))


if __name__ == "__main__":
    # 自测
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert insertion_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert insertion_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert insertion_sort([2, 2, 2]) == [2, 2, 2]
    assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert insertion_sort([5, 2, 9, 1, 5, 6]) == sorted([5, 2, 9, 1, 5, 6])
    original = [5, 2, 9, 1, 5, 6]
    insertion_sort(original)
    assert original == [5, 2, 9, 1, 5, 6]
    print("All tests passed.")
    main()
