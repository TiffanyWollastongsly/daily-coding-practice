"""Day 26: Backtracking（回溯）."""


def subsets(nums):
    """All subsets via choose / skip, restoring state after each choice."""
    result, path = [], []

    def dfs(i):
        if i == len(nums):
            result.append(path.copy())
            return
        path.append(nums[i])  # choose
        dfs(i + 1)
        path.pop()  # undo
        dfs(i + 1)  # skip

    dfs(0)
    return result


def permutations(nums):
    """All permutations via swapping, restoring the array after each branch."""
    result, arr = [], list(nums)

    def dfs(start):
        if start == len(arr):
            result.append(arr.copy())
            return
        for i in range(start, len(arr)):
            arr[start], arr[i] = arr[i], arr[start]
            dfs(start + 1)
            arr[start], arr[i] = arr[i], arr[start]  # undo

    dfs(0)
    return result


if __name__ == "__main__":
    assert subsets([]) == [[]]
    assert sorted(map(tuple, subsets([1, 2, 3]))) == sorted(
        map(tuple, [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    )
    assert permutations([]) == [[]]
    assert sorted(map(tuple, permutations([1, 2, 3]))) == sorted(
        map(tuple, [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
    )
    assert len(permutations([1, 2, 3, 4])) == 24
    print("All tests passed.")
    print(subsets([1, 2]), permutations([1, 2, 3])[:2])
