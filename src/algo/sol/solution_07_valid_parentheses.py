def is_valid_parentheses(text: str) -> bool:
    matching_open = {")": "(", "]": "[", "}": "{"}
    opening = set(matching_open.values())
    stack: list[str] = []

    for character in text:
        if character in opening:
            stack.append(character)
        elif character in matching_open:
            if not stack or stack.pop() != matching_open[character]:
                return False

    return not stack


if __name__ == "__main__":
    assert is_valid_parentheses("({[]})")
    assert is_valid_parentheses("")
    assert is_valid_parentheses("a+(b*c)")
    assert not is_valid_parentheses("([)]")
    assert not is_valid_parentheses("(")
