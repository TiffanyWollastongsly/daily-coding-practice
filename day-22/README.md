# Day 22: Two Pointers（双指针）

## 做法

双指针从序列两端向中间移动，每步根据比较结果移动一端，整体 O(n)。

1. `two_sum_sorted(nums, target)`：在已排序列表中，左右指针之和太小就右移左指针，太大就左移右指针，相等即返回下标。
2. `sorted_squares(nums)`：已排序列表中绝对值最大的一定在两端，逐个把较大的平方填到结果末尾。

核心代码在 `two_pointers.py` 中。

## 运行方法

```bash
python3 day-22/two_pointers.py
```

输出先打印自测结果 `All tests passed.`，再演示两数之和与有序平方。

## 自测

文件末尾的 `assert` 覆盖了：一般情况、靠后的一对、无解、空列表、含负数的有序平方、全负数、空列表、单元素。
