from dsa_helpers import ListNode


# Merge two non-decreasing lists into one non-decreasing list and return its head.
# Either argument may be None.
def mergeTwoLists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    
    dummy = ListNode()
    current = dummy

    while list1 != None and list2 != None:
        if list1.val < list2.val:
            # list1 val is next
            current.next = list1
            list1 = list1.next
        else:
            # list2 val is next
            current.next = list2
            list2 = list2.next

        current = current.next

    # check which is None
    if list1 == None:
        current.next = list2
    else:
        current.next = list1

    return dummy.next
