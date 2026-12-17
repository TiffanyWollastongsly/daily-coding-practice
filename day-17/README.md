# Day 17: Union-Find（并查集）

## 做法

并查集管理一组互不相交的集合，每个集合用一个根节点代表。

1. `find(item)`：沿父指针一路往上找到根节点；顺带做路径压缩，把沿途节点的父指针直接指向根，下次查找更快。
2. `union(first, second)`：找到两个元素的根，不同就把一个根挂到另一个根下面合并；已在同一集合返回 `False`。
3. `connected(first, second)`：两个元素的根相同就是同一集合。
4. `count()`：还剩几个互不相交的集合。

核心代码在 `union_find.py` 的 `UnionFind` 类中。

## 运行方法

```bash
python3 day-17/union_find.py
```

输出先打印自测结果 `All tests passed.`，再演示 5 个元素合并成两组后的连通情况。

## 自测

文件末尾的 `assert` 覆盖了：初始各成一组、合并、重复合并返回 `False`、传递连通、集合计数、全部合并成一组、单元素集合。
