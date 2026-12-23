"""Shared test helpers for the Python DSA exercises (mirrors common/*.hpp)."""
import contextlib
import random
import time
from collections import deque

import pytest


# ---------------------------------------------------------------- lists
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(vals):
    dummy = ListNode()
    tail = dummy
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def build_list_with_cycle(vals, pos):
    """Tail links back to the node at index `pos`; pos = -1 means no cycle."""
    head = build_list(vals)
    if pos < 0 or head is None:
        return head
    target = head
    for _ in range(pos):
        target = target.next
    tail = head
    while tail.next:
        tail = tail.next
    tail.next = target
    return head


def to_list(head, limit=1_000_000):
    out = []
    while head is not None:
        if len(out) == limit:
            raise RuntimeError("list exceeds node limit (cycle?)")
        out.append(head.val)
        head = head.next
    return out


class RandomListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.random = None


def build_random_list(spec):
    """Each entry is (value, index of the random target or -1)."""
    nodes = [RandomListNode(v) for v, _ in spec]
    for i, (_, r) in enumerate(spec):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if r >= 0:
            nodes[i].random = nodes[r]
    return nodes[0] if nodes else None


def to_random_spec(head, limit=1_000_000):
    """Inverse of build_random_list; a random pointer outside the list is -2."""
    nodes = []
    index = {}
    while head is not None:
        if len(nodes) == limit:
            raise RuntimeError("list exceeds node limit (cycle?)")
        index[id(head)] = len(nodes)
        nodes.append(head)
        head = head.next
    out = []
    for n in nodes:
        r = -1
        if n.random is not None:
            r = index.get(id(n.random), -2)
        out.append((n.val, r))
    return out


# ---------------------------------------------------------------- trees
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(level_order):
    if not level_order or level_order[0] is None:
        return None
    root = TreeNode(level_order[0])
    q = deque([root])
    i = 1
    while q and i < len(level_order):
        node = q.popleft()
        if i < len(level_order) and level_order[i] is not None:
            node.left = TreeNode(level_order[i])
            q.append(node.left)
        i += 1
        if i < len(level_order) and level_order[i] is not None:
            node.right = TreeNode(level_order[i])
            q.append(node.right)
        i += 1
    return root


def to_level_order(root, limit=1_000_000):
    out = []
    q = deque([root])
    seen = 0
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        seen += 1
        if seen > limit:
            raise RuntimeError("tree exceeds node limit (cycle?)")
        out.append(n.val)
        q.append(n.left)
        q.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    q = deque([root] if root else [])
    while q:
        n = q.popleft()
        if n.val == val:
            return n
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
    return None


def build_chain(n):
    dummy = TreeNode()
    tail = dummy
    for i in range(n):
        tail.right = TreeNode(i)
        tail = tail.right
    return dummy.right


def build_balanced_bst(sorted_vals):
    if not sorted_vals:
        return None
    root = TreeNode()
    # (node, lo, hi) work stack; mid = lo + (hi - lo) // 2 matches the C++ helper.
    stack = [(root, 0, len(sorted_vals) - 1)]
    while stack:
        node, lo, hi = stack.pop()
        mid = lo + (hi - lo) // 2
        node.val = sorted_vals[mid]
        if lo <= mid - 1:
            node.left = TreeNode()
            stack.append((node.left, lo, mid - 1))
        if mid + 1 <= hi:
            node.right = TreeNode()
            stack.append((node.right, mid + 1, hi))
    return root


# ---------------------------------------------------------------- graphs
def edges_to_graph(n, edges, directed):
    g = [[] for _ in range(n)]
    for e in edges:
        g[e[0]].append(e[1])
        if not directed:
            g[e[1]].append(e[0])
    return g


def weighted_edges_to_graph(n, edges, directed):
    g = [[] for _ in range(n)]
    for u, v, w in edges:
        g[u].append((v, w))
        if not directed:
            g[v].append((u, w))
    return g


# ---------------------------------------------------------------- random
_rng = random.Random(20261006)


def rng():
    return _rng


def rand_int(lo, hi):
    return _rng.randint(lo, hi)


def rand_list(n, lo, hi):
    return [rand_int(lo, hi) for _ in range(n)]


def rand_string(n, lo="a", hi="z"):
    a, b = ord(lo), ord(hi)
    return "".join(chr(rand_int(a, b)) for _ in range(n))


# ---------------------------------------------------------------- timing
@contextlib.contextmanager
def assert_fast(seconds):
    start = time.perf_counter()
    yield
    t = time.perf_counter() - start
    if t > seconds:
        pytest.fail(f"took {t:.2f}s, limit {seconds}s (too slow for the target complexity)")
