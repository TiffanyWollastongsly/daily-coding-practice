"""Day 20: Sliding Window（滑动窗口）

滑动窗口维护一个在序列上移动的区间，用增删两端元素的方式
在 O(n) 时间内求固定长度子数组的最大和、以及无重复字符的
最长子串长度，避免对每个起点重新扫描。
"""


def max_subarray_sum(nums, k):
    """Return the largest sum of any contiguous subarray of length k."""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def longest_unique_substring(text):
    """Return the length of the longest substring without repeats."""
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def main():
    nums = [2, 1, 5, 1, 3, 2]
    print("max sum of 3 in", nums, "=", max_subarray_sum(nums, 3))
    print("longest unique in 'abcabcbb' =", longest_unique_substring("abcabcbb"))


if __name__ == "__main__":
    assert max_subarray_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_subarray_sum([1, 2, 3], 1) == 3
    assert max_subarray_sum([1, 2, 3], 3) == 6
    assert max_subarray_sum([-1, -2, -3], 2) == -3
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    print("All tests passed.")
    main()
