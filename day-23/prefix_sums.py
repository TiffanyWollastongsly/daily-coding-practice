"""Day 23: Prefix Sums（前缀和）."""


def build_prefix(nums):
    """Return prefix sums where prefix[i] is the sum of nums[:i]."""
    prefix = [0]
    for value in nums:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """Return sum of the original list over [left, right] inclusive, in O(1)."""
    return prefix[right + 1] - prefix[left]


def count_subarrays_with_sum(nums, target):
    """Count subarrays summing to target using prefix sums and a hash map."""
    seen = {0: 1}
    running = 0
    count = 0
    for value in nums:
        running += value
        count += seen.get(running - target, 0)
        seen[running] = seen.get(running, 0) + 1
    return count


if __name__ == "__main__":
    prefix = build_prefix([3, -1, 4, 1, 5])
    assert prefix == [0, 3, 2, 6, 7, 12]
    assert range_sum(prefix, 0, 4) == 12
    assert range_sum(prefix, 1, 3) == 4
    assert range_sum(prefix, 2, 2) == 4
    assert build_prefix([]) == [0]
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3
    assert count_subarrays_with_sum([], 0) == 0
    assert count_subarrays_with_sum([5], 5) == 1
    print("All tests passed.")
    print(prefix)
    print(range_sum(prefix, 1, 3))
