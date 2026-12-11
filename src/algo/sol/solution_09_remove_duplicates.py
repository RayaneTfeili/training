def remove_duplicates(values: list[int]) -> int:
    if not values:
        return 0

    write_index = 1
    for read_index in range(1, len(values)):
        if values[read_index] != values[write_index - 1]:
            values[write_index] = values[read_index]
            write_index += 1

    return write_index


if __name__ == "__main__":
    numbers = [1, 1, 2, 2, 3]
    unique_count = remove_duplicates(numbers)
    assert numbers[:unique_count] == [1, 2, 3]
    assert remove_duplicates([]) == 0
    single_value = [7]
    assert remove_duplicates(single_value) == 1
