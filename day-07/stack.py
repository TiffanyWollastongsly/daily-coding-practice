"""Day 7: Stack（栈）

用栈检查括号是否配对：()、[]、{} 三种括号必须正确嵌套闭合。

做法：从左往右扫描，遇到左括号就压栈，遇到右括号就弹出
栈顶检查是否配对；最后栈空才是合法的。
"""


def is_balanced(text: str) -> bool:
    """Return True if all brackets in text are correctly matched."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def main() -> None:
    examples = ["()", "([])", "{[()]}", "([)]", "((()", "", "a + (b * [c - d])"]
    for example in examples:
        print(f"{example!r:24} -> {is_balanced(example)}")


if __name__ == "__main__":
    # 自测
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("a + (b * [c - d])") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("((()") is False
    assert is_balanced("{[}]") is False
    assert is_balanced("())") is False
    print("All tests passed.")
    main()
