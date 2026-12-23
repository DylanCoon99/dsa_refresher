from dsa_helpers import ListNode


# Approach: Floyd's tortoise and hare; slow moves 1 step, fast moves 2.
# Key insight: inside a cycle the fast pointer gains one node per step on the slow one, so they must meet.
# Time: O(n)  Space: O(1)
# Brute force: a set of visited nodes, O(n) space (the tests accept it too).
def hasCycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
