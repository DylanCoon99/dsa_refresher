# Approach: post-order; each node returns its best downward path sum (clamping negative child arms to 0) and records node + both arms as a candidate.
# Key insight: a path has a highest node; there it uses up to two downward arms, but it hands only one arm up to its parent.
# Time: O(n)  Space: O(h)
# Brute force: for every pair of nodes compute the path sum, O(n^2) pairs (each O(h) to sum).
from dsa_helpers import TreeNode


def maxPathSum(root: TreeNode) -> int:
    best = root.val

    def down(n: TreeNode | None) -> int:
        nonlocal best
        if n is None:
            return 0
        l = max(0, down(n.left))
        r = max(0, down(n.right))
        best = max(best, n.val + l + r)
        return n.val + max(l, r)

    down(root)
    return best
