from dsa_helpers import ListNode


# Approach: walk the list once, pointing each node's next at the node before it.
# Key insight: save next before overwriting it; the reversed prefix grows by one node per step.
# Time: O(n)  Space: O(1)
# Brute force: copy values into a list and rewrite them reversed, O(n) space; recursion uses O(n) stack and raises RecursionError at 10^6.
def reverseList(head: ListNode | None) -> ListNode | None:
    prev = None
    while head is not None:
        nxt = head.next
        head.next = prev
        prev = head
        head = nxt
    return prev
