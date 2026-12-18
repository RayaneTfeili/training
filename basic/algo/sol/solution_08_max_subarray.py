def max_subarray_sum(values: list[int]) -> int:
    if not values:
        raise ValueError("values must not be empty")

    current_sum = best_sum = values[0]
    for value in values[1:]:
        current_sum = max(value, current_sum + value)
        best_sum = max(best_sum, current_sum)

    return best_sum


if __name__ == "__main__":
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([-5, -2, -8]) == -2
    try:
        max_subarray_sum([])
    except ValueError:
        pass
    else:
        raise AssertionError("an empty input should raise ValueError")
