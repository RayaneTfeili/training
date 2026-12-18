from collections import Counter


def _normalized_characters(text: str) -> str:
    folded = text.casefold()
    return "".join(character for character in folded if character.isalnum())


def are_anagrams(first: str, second: str) -> bool:
    return Counter(_normalized_characters(first)) == Counter(
        _normalized_characters(second)
    )


if __name__ == "__main__":
    assert are_anagrams("Dormitory", "Dirty room!!")
    assert are_anagrams("", "...")
    assert not are_anagrams("hello", "world")
