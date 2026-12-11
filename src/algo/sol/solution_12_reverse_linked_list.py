from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    previous: Optional[ListNode] = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


if __name__ == "__main__":
    first = ListNode(1, ListNode(2, ListNode(3)))
    reversed_head = reverse_linked_list(first)
    assert reversed_head is not None and reversed_head.value == 3
    assert reversed_head.next is not None and reversed_head.next.value == 2
    assert reversed_head.next.next is not None
    assert reversed_head.next.next.value == 1
    assert reversed_head.next.next.next is None
    assert reverse_linked_list(None) is None
