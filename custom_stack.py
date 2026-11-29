def is_valid_parentheses(s: str) -> bool:
    """Return whether the brackets in the string are balanced."""
    stack = []
    matching_openers = {")": "(", "]": "[", "}": "{"}

    for character in s:
        if character in "([{":
            stack.append(character)
        elif character in matching_openers:
            if not stack or stack.pop() != matching_openers[character]:
                return False

    return not stack
