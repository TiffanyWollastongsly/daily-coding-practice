"""Day 15: Dynamic Programming（动态规划）

用动态规划解两个经典问题：爬楼梯和凑硬币。
核心思想：把大问题拆成小问题，算过的小问题答案存下来，
后面直接查表，不再重复计算。
"""


def climb_stairs(n):
    """Ways to climb n stairs taking 1 or 2 steps at a time."""
    if n <= 2:
        return n
    previous, current = 1, 2
    for _ in range(3, n + 1):
        previous, current = current, previous + current
    return current


def coin_change(coins, amount):
    """Fewest coins that sum to amount, or -1 if impossible."""
    impossible = amount + 1
    best = [0] + [impossible] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                best[total] = min(best[total], best[total - coin] + 1)
    return best[amount] if best[amount] != impossible else -1


def main():
    print("climb 5 stairs:", climb_stairs(5), "ways")
    print("coins [1, 2, 5] for 11:", coin_change([1, 2, 5], 11))


if __name__ == "__main__":
    # 自测
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    assert coin_change([1, 2, 5], 0) == 0
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 5) == 5
    assert coin_change([1, 3, 4], 6) == 2
    print("All tests passed.")
    main()
