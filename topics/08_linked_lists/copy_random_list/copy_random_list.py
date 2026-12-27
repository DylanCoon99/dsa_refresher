from dsa_helpers import RandomListNode


# Deep copy: new nodes, same values; next/random of the copy point only to copy nodes.
# The original list must be unchanged afterwards. None -> None.
def copyRandomList(head: RandomListNode | None) -> RandomListNode | None:

    curr_1 = head

    dummy = RandomListNode(0)
    curr_2 = dummy

    list_map = dict()

    # this clones the list without the random ptrs
    while curr_1 != None:
        # create a new node
        curr_2.next = RandomListNode(curr_1.val)

        list_map[curr_1] = curr_2.next

        # update the curr ptrs
        curr_2 = curr_2.next
        curr_1 = curr_1.next

    curr_1 = head

    while curr_1 != None:
        # for each node in the original list; update the random ptr in the copy

        node_2 = list_map[curr_1]
        node_2.random = list_map.get(curr_1.random, None)
        curr_1 = curr_1.next


    return dummy.next
