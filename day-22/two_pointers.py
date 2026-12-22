"""Day 22: Two Pointers（双指针）."""


def two_sum_sorted(nums, target):
    """Return indices of two numbers in a sorted list that sum to target."""
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def sorted_squares(nums):
    """Return squares of a sorted list, in sorted order."""
    result = [0] * len(nums)
    left, right = 0, len(nums) - 1
    for pos in range(len(nums) - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            result[pos] = nums[left] ** 2
            left += 1
        else:
            result[pos] = nums[right] ** 2
            right -= 1
    return result


if __name__ == "__main__":
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([1, 2, 4, 8], 12) == (2, 3)
    assert two_sum_sorted([1, 2, 3], 100) is None
    assert two_sum_sorted([], 0) is None
    assert sorted_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sorted_squares([-2, -1]) == [1, 4]
    assert sorted_squares([]) == []
    assert sorted_squares([5]) == [25]
    print("All tests passed.")
    print(two_sum_sorted([2, 7, 11, 15], 9))
    print(sorted_squares([-4, -1, 0, 3, 10]))
