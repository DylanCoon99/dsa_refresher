# Approach: preorder with "#" for a missing child, tokens separated by commas; deserialize reads tokens in the same order.
# Key insight: null markers make the preorder alone unambiguous, so no inorder or level information is needed.
# Time: O(n)  Space: O(n)
# Brute force: store preorder and inorder separately and rebuild (needs distinct values and doubles the output).
from dsa_helpers import TreeNode


def serialize(root: TreeNode | None) -> str:
    out: list[str] = []

    def write(n: TreeNode | None) -> None:
        if n is None:
            out.append("#")
            return
        out.append(str(n.val))
        write(n.left)
        write(n.right)

    write(root)
    return ",".join(out)


def deserialize(data: str) -> TreeNode | None:
    tokens = data.split(",")
    pos = 0

    def read() -> TreeNode | None:
        nonlocal pos
        tok = tokens[pos]
        pos += 1
        if tok == "#":
            return None
        node = TreeNode(int(tok))
        node.left = read()
        node.right = read()
        return node

    return read()
