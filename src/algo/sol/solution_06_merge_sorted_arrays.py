def merge_sorted_arrays(first: list[int], second: list[int]) -> list[int]:
    merged: list[int] = []
    first_index = 0
    second_index = 0

    while first_index < len(first) and second_index < len(second):
        if first[first_index] <= second[second_index]:
            merged.append(first[first_index])
            first_index += 1
        else:
            merged.append(second[second_index])
            second_index += 1

    merged.extend(first[first_index:])
    merged.extend(second[second_index:])
    return merged


if __name__ == "__main__":
    assert merge_sorted_arrays([1, 4, 7], [2, 3, 8]) == [1, 2, 3, 4, 7, 8]
    assert merge_sorted_arrays([], [1, 2]) == [1, 2]
    assert merge_sorted_arrays([], []) == []
