# Day 15: Dynamic Programming（动态规划）

## 做法

用动态规划解两个经典问题：核心是把大问题拆成小问题，算过的答案存下来查表，不重复计算。

1. `climb_stairs(n)`：爬 n 级楼梯、每次 1 或 2 级的方法数。到第 n 级的方法数 = 到 n-1 级 + 到 n-2 级，只保留前两个数滚动更新。
2. `coin_change(coins, amount)`：用最少的硬币凑出金额。`best[x]` 表示凑出 x 的最少硬币数，从 1 算到 amount，每步试一遍所有硬币面额取最小；凑不出返回 -1。

核心代码在 `dynamic_programming.py` 中。

## 运行方法

```bash
python3 day-15/dynamic_programming.py
```

输出先打印自测结果 `All tests passed.`，再演示爬 5 级楼梯和用 [1, 2, 5] 凑 11。

## 自测

文件末尾的 `assert` 覆盖了：爬楼梯 1/2/3/5/10 级，凑硬币金额 0、经典例子 [1, 2, 5] 凑 11、凑不出返回 -1、只有 1 元硬币、[1, 3, 4] 凑 6（贪心会选错，动态规划选对）。
