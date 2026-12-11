def linear_search(values: list[int], target: int) -> int:
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    assert linear_search([4, 2, 7, 2], 2) == 1
    assert linear_search([4, 2, 7], 9) == -1
    assert linear_search([], 1) == -1
