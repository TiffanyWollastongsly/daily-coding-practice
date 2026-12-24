"""Day 24: Monotonic Stack（单调栈）."""


def next_greater_element(nums):
    """For each value, return the first greater value to its right, or -1. O(n)."""
    result = [-1] * len(nums)
    stack = []  # indices whose values are decreasing
    for i, value in enumerate(nums):
        while stack and nums[stack[-1]] < value:
            result[stack.pop()] = value
        stack.append(i)
    return result


def daily_temperatures(temps):
    """Days to wait for a warmer temperature, or 0 if none. O(n)."""
    result = [0] * len(temps)
    stack = []
    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


if __name__ == "__main__":
    assert next_greater_element([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_element([5, 4, 3, 2, 1]) == [-1, -1, -1, -1, -1]
    assert next_greater_element([1, 2, 3, 4]) == [2, 3, 4, -1]
    assert next_greater_element([]) == []
    assert next_greater_element([7]) == [-1]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([60, 50, 40]) == [0, 0, 0]
    assert daily_temperatures([]) == []
    print("All tests passed.")
    print(next_greater_element([2, 1, 2, 4, 3]))
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
