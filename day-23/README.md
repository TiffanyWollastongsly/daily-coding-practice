# Day 23: Prefix Sums（前缀和）

## 做法

先用 O(n) 建好前缀和数组 `prefix`，其中 `prefix[i]` 是前 `i` 个元素之和。之后任意区间 `[left, right]` 的和只需一次减法：`prefix[right + 1] - prefix[left]`，查询 O(1)。

1. `build_prefix(nums)`：逐个累加，得到长度为 `n + 1` 的前缀和。
2. `range_sum(prefix, left, right)`：用两个前缀和之差得到闭区间和。
3. `count_subarrays_with_sum(nums, target)`：边扫边记录出现过的前缀和次数；当前前缀和减去 `target` 出现过几次，就有几个以当前位置结尾的子数组和为 `target`，整体 O(n)。

核心代码在 `prefix_sums.py` 中。

## 运行方法

```bash
python3 day-23/prefix_sums.py
```

输出先打印自测结果 `All tests passed.`，再演示前缀和与区间和。

## 自测

文件末尾的 `assert` 覆盖了：含负数的前缀和、全区间和、子区间和、单元素区间、空列表、和为目标值的子数组计数（含负数与零）。
