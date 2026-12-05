"""Day 5: Binary Search（二分查找）

在一个已排序列表里找目标值，返回它的下标，找不到返回 -1。
"""


def binary_search(arr, target):
    """迭代二分查找：时间 O(log n)、空间 O(1)。"""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_recursive(arr, target, lo=0, hi=None):
    """递归二分查找，与迭代版结果一致，用于对照。"""
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, hi)
    return binary_search_recursive(arr, target, lo, mid - 1)


def main():
    sample = [1, 3, 5, 7, 9, 11, 13, 15]
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search(sample, 1) == 0
    assert binary_search(sample, 15) == 7
    assert binary_search(sample, 9) == 4
    assert binary_search(sample, 2) == -1
    assert binary_search(sample, 16) == -1
    assert binary_search(sample, 0) == -1
    for target in sample:
        assert binary_search_recursive(sample, target) == binary_search(sample, target)
    assert binary_search_recursive([], 5) == -1
    assert binary_search_recursive(sample, 8) == -1
    print("All tests passed.")
    print("binary_search([1, 3, 5, 7, 9, 11, 13, 15], 9) =", binary_search(sample, 9))
    print("binary_search([1, 3, 5, 7, 9, 11, 13, 15], 2) =", binary_search(sample, 2))


if __name__ == "__main__":
    main()
