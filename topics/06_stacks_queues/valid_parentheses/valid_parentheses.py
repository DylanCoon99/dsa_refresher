# Return True if every bracket in s ("()[]{}") is closed by the same type, in the right order.
# The empty string is balanced.
def isValid(s: str) -> bool:
    
    brackets = {"}": "{", ")": "(", "]": "["}

    stack = []

    for char in s:
        if char in brackets.values():
            stack.append(char)
        elif len(stack) > 0 and brackets[char] == stack[-1]:
            stack.pop()
        else:
            return False

    return len(stack) == 0
