from dsa_helpers import RandomListNode


# Approach: first pass creates a copy of every node and records original -> copy in a dict; second pass wires next and random through the dict.
# Key insight: the dict answers "which copy does this random pointer correspond to?" in O(1), instead of walking the list to find it.
# Time: O(n)  Space: O(n)
# Brute force: for each node, find its random target's index by walking from the head, then walk the copy to that index: O(n^2).
def copyRandomList(head: RandomListNode | None) -> RandomListNode | None:
    copy_of: dict[RandomListNode, RandomListNode] = {}
    p = head
    while p is not None:
        copy_of[p] = RandomListNode(p.val)
        p = p.next
    p = head
    while p is not None:
        c = copy_of[p]
        c.next = copy_of[p.next] if p.next is not None else None
        c.random = copy_of[p.random] if p.random is not None else None
        p = p.next
    return copy_of[head] if head is not None else None
