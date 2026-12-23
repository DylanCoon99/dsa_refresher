from dsa_helpers import ListNode


# Approach: dummy head; advance `fast` n steps ahead of `slow`, then move both until fast.next is None; slow is just before the target.
# Key insight: keeping two pointers n apart finds the n-th from the end in one pass, and the dummy handles removing the head.
# Time: O(n)  Space: O(1)
# Brute force: count the length L, then walk to node L - n: two passes.
def removeNthFromEnd(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next is not None:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next
