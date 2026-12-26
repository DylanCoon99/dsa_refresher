from dsa_helpers import ListNode


# Remove the n-th node from the END (n = 1 is the last node); return the new head.
# 1 <= n <= list length.
def removeNthFromEnd(head: ListNode | None, n: int) -> ListNode | None:
    
    # naive approach: two passes; get the length of the list in the first pass, remove the len(list) - n element on the second pass

    # how can I do in one pass?
    # solution: two pointers that are spaced n nodes apart

    dummy = ListNode()
    dummy.next = head

    ptr1 = dummy
    ptr2 = dummy


    for i in range(n):
        ptr2 = ptr2.next
    
    while (ptr2.next != None):
        ptr1 = ptr1.next
        ptr2 = ptr2.next


    temp = ptr1.next.next
    ptr1.next = temp

    return dummy.next
