"""Day 8: Dictionary Statistics（字典统计）

统计一段文本里每个单词出现的次数，返回字典，
再按次数从高到低列出最常见的词。

做法：先把文本转小写、去掉标点，只保留字母数字，
再用字典逐个计数；排序时按次数降序、词本身升序。
"""

import re


def word_counts(text: str) -> dict:
    """Count how often each word appears (case-insensitive)."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(text: str, n: int = 3) -> list:
    """Return the n most frequent (word, count) pairs."""
    counts = word_counts(text)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]


def main() -> None:
    sample = "the cat sat on the mat, the cat slept"
    print("counts:", word_counts(sample))
    print("top 3:", most_common(sample, 3))


if __name__ == "__main__":
    # 自测
    assert word_counts("") == {}
    assert word_counts("hello") == {"hello": 1}
    assert word_counts("Hello hello HELLO") == {"hello": 3}
    assert word_counts("one two one") == {"one": 2, "two": 1}
    assert word_counts("a, b! a?") == {"a": 2, "b": 1}
    assert word_counts("the cat sat on the mat, the cat slept") == {
        "the": 3, "cat": 2, "sat": 1, "on": 1, "mat": 1, "slept": 1,
    }
    assert most_common("one two one", 1) == [("one", 2)]
    assert most_common("b a b a c", 2) == [("a", 2), ("b", 2)]
    print("All tests passed.")
    main()
