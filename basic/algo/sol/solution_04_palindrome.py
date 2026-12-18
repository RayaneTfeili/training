def is_palindrome(text: str) -> bool:
    characters = [character.casefold() for character in text if character.isalnum()]
    left = 0
    right = len(characters) - 1

    while left < right:
        if characters[left] != characters[right]:
            return False
        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("")
    assert not is_palindrome("hello")
