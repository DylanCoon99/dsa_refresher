from dsa_helpers import ListNode


# Reverse the list and return the new head. None -> None.
# Aim for the iterative form: 10^6 nodes is far deeper than Python's recursion limit.
def reverseList(head: ListNode | None) -> ListNode | None:
    
    if head == None: return head

    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
        
    return prev
