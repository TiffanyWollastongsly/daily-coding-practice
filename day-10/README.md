# Day 10: Linked List（链表）

## 做法

实现一个单向链表：每个节点只存自己的值和下一个节点的引用。

1. `append(value)`：走到链表末尾，把新节点接上；空链表时新节点就是头节点。
2. `find(value)`：从头逐个比较，找得到返回 `True`。
3. `remove(value)`：找到目标节点的前一个节点，把它的 `next` 跳过目标节点；删头节点时直接移动 `head`。
4. `reverse()`：逐个把节点的 `next` 指向前一个节点，原地反转整个链表。
5. `to_list()`：把链表转成普通列表，方便打印和自测。

核心代码在 `linked_list.py` 的 `Node` 和 `LinkedList` 类中。

## 运行方法

```bash
python3 day-10/linked_list.py
```

输出先打印自测结果 `All tests passed.`，再演示链表 [1, 2, 3] 及其反转结果。

## 自测

文件末尾的 `assert` 覆盖了：空链表、追加、查找（存在与不存在）、删除中间节点、删除不存在的值、删除头节点、反转。
