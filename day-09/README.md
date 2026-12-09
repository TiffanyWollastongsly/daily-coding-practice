# Day 9: Queue（队列）

## 做法

用两个栈实现一个先进先出（FIFO）队列。

1. `enqueue(value)`：把元素压入 in 栈。
2. `dequeue()`：如果 out 栈为空，就把 in 栈全部倒进 out 栈，再弹出 out 栈顶——这样最先入队的元素总是最先出来；空队列出队会抛 `IndexError`。
3. `peek()`：看一眼队首元素但不取出；`is_empty()` 和 `len()` 报告队列状态。

核心代码在 `queue.py` 的 `Queue` 类中。

## 运行方法

```bash
python3 day-09/queue.py
```

输出先打印自测结果 `All tests passed.`，再演示入队 1、2、3 后的队首和出队顺序。

## 自测

文件末尾的 `assert` 覆盖了：空队列、入队出队顺序、中间再入队、空队列出队抛错、连续入队 0–4 再按顺序出队。
