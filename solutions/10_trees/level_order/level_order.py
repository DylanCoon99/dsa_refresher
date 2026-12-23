# Approach: BFS with a queue; at the start of each round, the queue holds exactly one level, so process that many nodes.
# Key insight: snapshot the queue size before the inner loop to separate levels.
# Time: O(n)  Space: O(w)
# Brute force: compute each node's depth recursively, then bucket values by depth (also O(n)).
from collections import deque

from dsa_helpers import TreeNode


def levelOrder(root: TreeNode | None) -> list[list[int]]:
    out: list[list[int]] = []
    q = deque([root] if root else [])
    while q:
        row = []
        for _ in range(len(q)):
            n = q.popleft()
            row.append(n.val)
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
        out.append(row)
    return out
