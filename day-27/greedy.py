"""Day 27: Greedy algorithms (贪心算法)."""


def max_non_overlapping(intervals):
    """Pick the most intervals that do not overlap.

    Greedy choice: always take the interval that finishes earliest,
    leaving the most room for everything after it.
    """
    chosen = []
    last_end = None
    for start, end in sorted(intervals, key=lambda iv: (iv[1], iv[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_coins_greedy(coins, amount):
    """Fewest coins for canonical coin systems, largest first.

    Works for systems like [1, 5, 10, 25]; not every coin system is
    greedy-safe, which is exactly where dynamic programming takes over.
    Returns None when the amount cannot be formed.
    """
    result = []
    remaining = amount
    for coin in sorted(coins, reverse=True):
        while remaining >= coin:
            result.append(coin)
            remaining -= coin
    return result if remaining == 0 else None


if __name__ == "__main__":
    assert max_non_overlapping([]) == []
    assert max_non_overlapping([(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)]) == [(1, 3), (3, 5), (5, 7)]
    assert max_non_overlapping([(1, 2), (2, 3), (3, 4)]) == [(1, 2), (2, 3), (3, 4)]
    assert min_coins_greedy([1, 5, 10, 25], 41) == [25, 10, 5, 1]
    assert min_coins_greedy([1, 5, 10, 25], 0) == []
    assert min_coins_greedy([5, 10], 7) is None
    print("All tests passed.")
    print(max_non_overlapping([(1, 3), (2, 4), (3, 5)]), min_coins_greedy([1, 5, 10, 25], 41))
