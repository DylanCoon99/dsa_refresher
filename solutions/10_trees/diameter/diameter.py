# Approach: one post-order pass returns each subtree's height (in nodes) and records the best left + right bend.
# Key insight: the longest path has a highest node, where it turns; its length is leftHeight + rightHeight.
# Time: O(n)  Space: O(h)
# Brute force: BFS from every node to find its farthest node, O(n^2) (recomputing both subtree heights at every node is O(n log n) balanced / O(n^2) skewed).
from dsa_helpers import TreeNode


def diameterOfBinaryTree(root: TreeNode | None) -> int:
    best = 0

    def height(n: TreeNode | None) -> int:
        nonlocal best
        if n is None:
            return 0
        l = height(n.left)
        r = height(n.right)
        best = max(best, l + r)
        return 1 + max(l, r)

    height(root)
    return best
