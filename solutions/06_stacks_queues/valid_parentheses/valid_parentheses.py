# Approach: push each opening bracket; each closing bracket must match the stack top. Valid iff nothing is left.
# Key insight: the bracket that must be closed next is always the most recently opened one, which is LIFO.
# Time: O(n)  Space: O(n)
# Brute force: repeatedly erase adjacent "()", "[]", "{}" pairs until none remain, O(n^2).
def isValid(s: str) -> bool:
    match = {")": "(", "]": "[", "}": "{"}
    open_stack: list[str] = []
    for c in s:
        if c in match:
            if not open_stack or open_stack.pop() != match[c]:
                return False
        else:
            open_stack.append(c)
    return not open_stack
