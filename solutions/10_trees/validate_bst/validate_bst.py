# Approach: pass down the nearest nodes that bound the allowed range and check each value strictly against them.
# Key insight: every node is constrained by all of its ancestors, not just its parent; Python ints are unbounded, so bounds could also be None / +-infinity.
# Time: O(n)  Space: O(h)
# Brute force: for each node, scan its entire left and right subtrees for violations, O(n^2) on a skewed tree.
from dsa_helpers import TreeNode


def _valid(n: TreeNode | None, lo: TreeNode | None, hi: TreeNode | None) -> bool:
    if n is None:
        return True
    if lo is not None and n.val <= lo.val:
        return False
    if hi is not None and n.val >= hi.val:
        return False
    return _valid(n.left, lo, n) and _valid(n.right, n, hi)


def isValidBST(root: TreeNode | None) -> bool:
    return _valid(root, None, None)
