# Day 8: Dictionary Statistics（字典统计）

## 做法

统计一段文本里每个单词出现的次数。

1. `word_counts(text)`：先把文本转小写，用正则只保留字母数字组成的词，再用字典逐个计数，`dict.get(word, 0) + 1`。
2. `most_common(text, n)`：把计数字典按次数降序、词本身升序排序，取前 n 个 `(词, 次数)`。

核心代码在 `word_count.py` 的 `word_counts()` 和 `most_common()` 函数中。

## 运行方法

```bash
python3 day-08/word_count.py
```

输出先打印自测结果 `All tests passed.`，再打印示例文本的词频字典和前 3 名。

## 自测

文件末尾的 `assert` 覆盖了：空文本、单个词、大小写不敏感、重复词、标点处理、完整句子统计，以及取前 n 名时次数相同按词典序排列。
