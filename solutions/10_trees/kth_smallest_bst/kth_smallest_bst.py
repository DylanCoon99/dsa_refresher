# Approach: iterative inorder traversal with an explicit stack; stop when the k-th node is popped.
# Key insight: a BST's inorder sequence is sorted, so the k-th node visited is the k-th smallest.
# Time: O(h + k)  Space: O(h)
# Brute force: full inorder traversal into a list, then index k - 1, O(n) time and space.
from dsa_helpers import TreeNode


def kthSmallest(root: TreeNode | None, k: int) -> int:
    st: list[TreeNode] = []
    cur = root
    while cur or st:
        while cur:
            st.append(cur)
            cur = cur.left
        cur = st.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
    return -1  # not reached when 1 <= k <= n
