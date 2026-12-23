import heapq

from dsa_helpers import ListNode


# Approach: a min-heap holds the current head of each non-empty list; pop the smallest, append it, push its successor.
# Key insight: only k candidates compete for the next output node, and a heap picks the smallest in O(log k).
# Time: O(N log k)  Space: O(k)
# Brute force: merge the lists one by one into an accumulator, O(N * k) node steps.
def mergeKLists(lists: list[ListNode | None]) -> ListNode | None:
    # ListNode is not orderable, so the heap holds (val, list index, node); the unique index breaks ties.
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node is not None]
    heapq.heapify(heap)
    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next is not None:
            heapq.heappush(heap, (node.next.val, i, node.next))
    tail.next = None
    return dummy.next
