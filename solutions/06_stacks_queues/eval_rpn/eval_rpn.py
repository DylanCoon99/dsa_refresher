# Approach: push numbers; on an operator pop the right then left operand, apply, push the result.
# Key insight: a postfix operator always applies to the two most recent values, so a stack evaluates it in one pass.
# Time: O(n)  Space: O(n)
# Brute force: repeatedly scan for the first operator and collapse it with the two tokens before it, O(n^2).
def evalRPN(tokens: list[str]) -> int:
    st: list[int] = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = st.pop()
            a = st.pop()
            if t == "+":
                st.append(a + b)
            elif t == "-":
                st.append(a - b)
            elif t == "*":
                st.append(a * b)
            else:
                # Python's // floors; the task truncates toward zero.
                q = abs(a) // abs(b)
                st.append(q if (a < 0) == (b < 0) else -q)
        else:
            st.append(int(t))
    return st[-1]
