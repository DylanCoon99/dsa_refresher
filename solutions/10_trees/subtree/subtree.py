# Approach: for every node of root, test whether the tree rooted there is identical to subRoot.
# Key insight: "identical" must cover all descendants, and every node (not just the first one with a matching value) is a candidate.
# Time: O(n * m)  Space: O(h)
# Brute force: the same idea (n * m); serialization plus substring search gets O(n + m) but needs care with delimiters.
from dsa_helpers import TreeNode


def _same(a: TreeNode | None, b: TreeNode | None) -> bool:
    if a is None or b is None:
        return a is b
    return a.val == b.val and _same(a.left, b.left) and _same(a.right, b.right)


def isSubtree(root: TreeNode | None, subRoot: TreeNode | None) -> bool:
    if root is None:
        return subRoot is None
    return _same(root, subRoot) or isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)
