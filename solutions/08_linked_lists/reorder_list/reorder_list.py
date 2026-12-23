from dsa_helpers import ListNode


# Approach: find the middle with slow/fast pointers, reverse the second half, then interleave the two halves.
# Key insight: "front, back, front, back" is just a merge of the first half with the reversed second half.
# Time: O(n)  Space: O(1)
# Brute force: store the nodes in a Python list and relink with two indices, O(n) space.
def reorderList(head: ListNode | None) -> None:
    if head is None or head.next is None:
        return
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    second = slow.next  # first node of the second half
    slow.next = None
    prev = None
    while second is not None:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    a, b = head, prev
    while b is not None:
        an, bn = a.next, b.next
        a.next = b
        b.next = an
        a, b = an, bn
