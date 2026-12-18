from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next if slow is not None else None
        fast = fast.next.next
        if slow is fast:
            return True

    return False


if __name__ == "__main__":
    first = ListNode(1)
    second = ListNode(2)
    third = ListNode(3)
    first.next = second
    second.next = third
    assert not has_cycle(first)
    third.next = second
    assert has_cycle(first)
    assert not has_cycle(None)
