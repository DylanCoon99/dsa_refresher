from dsa_helpers import ListNode


# Rearrange in place: L0 -> L1 -> ... -> Ln  becomes  L0 -> Ln -> L1 -> Ln-1 -> ...
# Reuse the existing nodes (no new nodes, values untouched); the head stays the head.
def reorderList(head: ListNode | None) -> None:
    
    if head == None: return

    # two ptr solution
    # 1 ptr walking forward; 1 ptr walking backward
    prev_map = dict() # maps a node to it's previous node

    ptr1 = head
    ptr2 = head
    
    prev = None

    while ptr2 != None:
        prev_map[ptr2] = prev
        prev = ptr2
        ptr2 = ptr2.next

    ptr2 = prev
    
    while ptr1 != ptr2:
        if ptr1.next == ptr2:
            break
        next_node = ptr1.next
        ptr1.next = ptr2
        prev = prev_map[ptr2]
        ptr2.next = next_node
        ptr2 = prev
        if not ptr2:
            break
        ptr2.next = None
        ptr1 = next_node

    return 
