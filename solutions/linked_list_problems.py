"""
Linked list interview problems.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from typing import Optional, List


class ListNode:
    """Singly linked list node."""
    __slots__ = ("val", "next")

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

    @classmethod
    def from_list(cls, values: List[int]) -> Optional["ListNode"]:
        """Build a linked list from a Python list. Returns head."""
        if not values:
            return None
        head = cls(values[0])
        node = head
        for v in values[1:]:
            node.next = cls(v)
            node = node.next
        return head

    def to_list(self) -> List[int]:
        """Convert linked list back to Python list."""
        result = []
        node = self
        while node is not None:
            result.append(node.val)
            node = node.next
        return result


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Reverse a singly linked list iteratively."""
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def has_cycle(head: Optional[ListNode]) -> bool:
    """Detect cycle using Floyd's tortoise and hare. O(1) space."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """Merge two sorted linked lists."""
    dummy = ListNode()
    tail = dummy
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 is not None else l2
    return dummy.next


def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:
    """Return the middle node (second of two if even)."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """Remove nth node from end of list."""
    dummy = ListNode(0, head)
    fast = slow = dummy
    # Advance fast by n+1 steps
    for _ in range(n + 1):
        if fast is None:
            return head
        fast = fast.next
    # Move both until fast hits the end
    while fast is not None:
        slow = slow.next
        fast = fast.next
    # Remove the node
    if slow.next is not None:
        slow.next = slow.next.next
    return dummy.next
