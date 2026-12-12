"""Day 12: Recursion（递归）

用递归解汉诺塔：把 n 个盘子从 A 柱移到 C 柱，
大盘子不能压小盘子，每次只能移一个。

做法：先把上面 n-1 个盘子移到 B 柱，
再把最大的盘子移到 C 柱，
最后把 n-1 个盘子从 B 柱移到 C 柱。
总步数是 2**n - 1。
"""


def hanoi(n, source="A", target="C", auxiliary="B"):
    """Return the list of (from_peg, to_peg) moves for n disks."""
    if n == 0:
        return []
    moves = hanoi(n - 1, source, auxiliary, target)
    moves.append((source, target))
    moves += hanoi(n - 1, auxiliary, target, source)
    return moves


def main():
    moves = hanoi(3)
    print(f"3 disks: {len(moves)} moves")
    for source, target in moves:
        print(f"  {source} -> {target}")


if __name__ == "__main__":
    # 自测
    assert hanoi(0) == []
    assert hanoi(1) == [("A", "C")]
    assert len(hanoi(2)) == 3
    assert len(hanoi(3)) == 7
    assert len(hanoi(4)) == 15
    assert hanoi(3) == [
        ("A", "C"), ("A", "B"), ("C", "B"), ("A", "C"),
        ("B", "A"), ("B", "C"), ("A", "C"),
    ]
    # 模拟一遍移动过程，验证大盘子从不压小盘子
    pegs = {"A": [3, 2, 1], "B": [], "C": []}
    for source, target in hanoi(3):
        disk = pegs[source].pop()
        assert not pegs[target] or pegs[target][-1] > disk
        pegs[target].append(disk)
    assert pegs == {"A": [], "B": [], "C": [3, 2, 1]}
    print("All tests passed.")
    main()
