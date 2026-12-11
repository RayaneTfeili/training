def longest_unique_substring_length(text: str) -> int:
    last_seen: dict[str, int] = {}
    window_start = 0
    longest = 0

    for index, character in enumerate(text):
        previous_index = last_seen.get(character, -1)
        if previous_index >= window_start:
            window_start = previous_index + 1
        last_seen[character] = index
        longest = max(longest, index - window_start + 1)

    return longest


if __name__ == "__main__":
    assert longest_unique_substring_length("abcabcbb") == 3
    assert longest_unique_substring_length("bbbbb") == 1
    assert longest_unique_substring_length("") == 0
