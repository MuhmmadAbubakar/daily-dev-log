"""Check that brackets are balanced using a stack."""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(text):
    stack = []
    for char in text:
        if char in "([{" :
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack


if __name__ == "__main__":
    print(is_valid("([{}])"))  # True
    print(is_valid("([)]"))  # False
