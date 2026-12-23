# Approach: DFS orders keep an explicit list of pending nodes as a stack; level order uses a deque.
# Key insight: the call stack of the recursive walk is just a stack of "nodes I still owe a visit"; make it explicit.
# Time: O(n)  Space: O(h) stack (O(n) worst case), O(w) queue
# Brute force: the recursive versions, O(n) time but O(n) call-stack depth on a chain: RecursionError at 10^5.
from collections import deque

from dsa_helpers import TreeNode


def preorderIterative(root: TreeNode | None) -> list[int]:
    out: list[int] = []
    st = [root] if root else []
    while st:
        n = st.pop()
        out.append(n.val)
        if n.right:
            st.append(n.right)
        if n.left:
            st.append(n.left)
    return out


def inorderIterative(root: TreeNode | None) -> list[int]:
    out: list[int] = []
    st: list[TreeNode] = []
    cur = root
    while cur or st:
        while cur:
            st.append(cur)
            cur = cur.left
        cur = st.pop()
        out.append(cur.val)
        cur = cur.right
    return out


def postorderIterative(root: TreeNode | None) -> list[int]:
    out: list[int] = []
    st: list[TreeNode] = []
    cur = root
    last = None  # last node visited
    while cur or st:
        while cur:
            st.append(cur)
            cur = cur.left
        top = st[-1]
        if top.right and top.right is not last:
            cur = top.right
        else:
            out.append(top.val)
            last = top
            st.pop()
    return out


def levelOrderFlat(root: TreeNode | None) -> list[int]:
    out: list[int] = []
    q = deque([root] if root else [])
    while q:
        n = q.popleft()
        out.append(n.val)
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
    return out
