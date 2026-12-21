# Day 21: Sliding Window（滑动窗口）

## 做法

滑动窗口维护一个在序列上移动的区间，每次移动只增删两端元素，整体 O(n)。

1. `max_subarray_sum(nums, k)`：先求前 k 个数的和，之后窗口右移一格时加上新进入的元素、减去离开的元素，记录最大值。
2. `longest_unique_substring(text)`：用字典记录每个字符上次出现的位置；右端扩张时若字符在窗口内重复过，就把左端跳到重复位置之后，记录窗口最大长度。

核心代码在 `sliding_window.py` 中。

## 运行方法

```bash
python3 day-21/sliding_window.py
```

输出先打印自测结果 `All tests passed.`，再演示固定长度子数组最大和与无重复字符最长子串。

## 自测

文件末尾的 `assert` 覆盖了：一般情况、k=1、k=全长、全负数、无重复子串的典型例子、全相同字符、空字符串。
