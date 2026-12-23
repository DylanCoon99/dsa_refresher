# Approach: compare the two roots, then recurse on the left pair and the right pair.
# Key insight: "both empty" is equal, "exactly one empty" is different; only then compare values and recurse.
# Time: O(min(n, m))  Space: O(h)
# Brute force: serialize both trees with null markers and compare the strings, O(n + m) with extra space.
from dsa_helpers import TreeNode


def isSameTree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None or q is None:
        return p is q
    return p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
