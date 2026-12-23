# Approach: recursively mirror both subtrees, then swap the two child pointers.
# Key insight: mirroring a tree is mirroring each child subtree and swapping which side they hang on.
# Time: O(n)  Space: O(h)
# Brute force: collect values level by level and rebuild the reversed rows, O(n) extra space.
from dsa_helpers import TreeNode


def invertTree(root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None
    left = invertTree(root.left)
    right = invertTree(root.right)
    root.left = right
    root.right = left
    return root
