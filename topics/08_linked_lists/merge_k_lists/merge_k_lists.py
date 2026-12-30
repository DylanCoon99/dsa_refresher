from dsa_helpers import ListNode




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




# Merge k sorted lists (entries may be None; the list may be empty) into one sorted list.
# Return None if there are no nodes. Target: O(N log k).
def mergeKLists(lists: list[ListNode | None]) -> ListNode | None:

    if len(lists) == 0: return None

    while len(lists) != 1:
        l1 = lists.pop(0)
        l2 = lists.pop(0)

        result = mergeTwoLists(l1, l2)
        lists.append(result)

    return lists[0]
