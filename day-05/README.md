# Day 5: Binary Search（二分查找）

## 做法

在一个已排序列表里找目标值，返回它的下标，找不到返回 -1。

1. `binary_search(arr, target)`：迭代法，每次取中间值比较，排除一半，时间 O(log n)、空间 O(1)。
2. `binary_search_recursive(arr, target)`：递归写法，与迭代版结果一致，用于对照。
3. 前提是列表已排序；无序列表上二分查找的结果不可靠。

核心代码在 `binary_search.py` 的 `binary_search()` 和 `binary_search_recursive()` 函数中。

## 运行方法

```bash
python3 day-05/binary_search.py
```

输出先打印自测结果 `All tests passed.`，再打印两个查找示例。

## 自测

文件末尾的 `assert` 覆盖了：空列表、单元素列表（找到/找不到）、首尾元素、中间元素、比最小值小、比最大值大、以及落在两个元素之间的值；两种写法的结果在每个元素上都一致。
