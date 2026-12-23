# Approach: the next preorder value is the root; its inorder index splits the remaining range into left and right subtrees.
# Key insight: preorder fixes the root, inorder fixes the sizes of the two sides; recurse with index ranges and a value -> index dict.
# Time: O(n)  Space: O(n) for the dict plus O(h) recursion
# Brute force: inorder.index(root) over the whole list (or slices copied at every level): O(n^2) with the whole-list scan.
from dsa_helpers import TreeNode


def buildTree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    pos = {v: i for i, v in enumerate(inorder)}  # value -> index in inorder
    nxt = 0  # next preorder index to use as a root

    def build(lo: int, hi: int) -> TreeNode | None:  # inorder range [lo, hi]
        nonlocal nxt
        if lo > hi:
            return None
        val = preorder[nxt]
        nxt += 1
        node = TreeNode(val)
        mid = pos[val]
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder) - 1)
