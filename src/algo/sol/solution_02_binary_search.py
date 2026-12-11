def binary_search(values: list[int], target: int) -> int:
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == "__main__":
    assert binary_search([-4, 0, 3, 8, 12], 8) == 3
    assert binary_search([-4, 0, 3, 8, 12], 2) == -1
    assert binary_search([], 1) == -1
