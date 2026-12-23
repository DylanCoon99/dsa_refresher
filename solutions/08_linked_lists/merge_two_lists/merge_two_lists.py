from dsa_helpers import ListNode


# Approach: a dummy head and a tail pointer; repeatedly append the smaller front node, then the leftover list.
# Key insight: the dummy head removes the "first output node" special case.
# Time: O(n + m)  Space: O(1)
# Brute force: dump both lists into a Python list, sort, rebuild: O((n+m) log(n+m)).
def mergeTwoLists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    while list1 is not None and list2 is not None:
        if list2.val < list1.val:
            tail.next = list2
            list2 = list2.next
        else:
            tail.next = list1
            list1 = list1.next
        tail = tail.next
    tail.next = list1 if list1 is not None else list2
    return dummy.next
