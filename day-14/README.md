# Day 14: Binary Search Tree（二叉搜索树）

## 做法

实现一棵二叉搜索树：每个节点左子树的数都比它小，右子树的数都比它大。

1. `insert(root, value)`：从根往下走，比当前节点小就去左边、大就去右边，走到空位就挂上新节点；重复值忽略。
2. `search(root, value)`：同样按大小选边往下找，走到空说明不存在。
3. `inorder(root)`：中序遍历（左 -> 根 -> 右），得到的正是从小到大排好的序列。
4. `build(values)`：把列表里的数逐个插入建树。

核心代码在 `binary_search_tree.py` 中。

## 运行方法

```bash
python3 day-14/binary_search_tree.py
```

输出先打印自测结果 `All tests passed.`，再打印示例树的中序遍历和查找结果。

## 自测

文件末尾的 `assert` 覆盖了：空树、单节点、两种插入顺序得到同一有序序列、重复值只存一份、查找存在与不存在的值。
