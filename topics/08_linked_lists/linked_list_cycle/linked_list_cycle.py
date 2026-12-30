from dsa_helpers import ListNode


# Return True if following next pointers from head ever revisits a node.
# Target: O(1) extra memory (Floyd's slow/fast pointers). Do not modify the list.
def hasCycle(head: ListNode | None) -> bool:
    
    if head == None or head.next == None: return False

    slow = head
    fast = head.next

    while fast != None and fast.next != None:
        if fast == slow:
            return True
        else:
            fast = fast.next.next
            slow = slow.next

    return False
