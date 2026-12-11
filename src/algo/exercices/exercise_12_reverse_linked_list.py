"""Exercise 12: Reverse a singly linked list.

Implement reverse_linked_list(head), which reverses the links and returns
the new head. Use O(1) extra space.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    raise NotImplementedError("Implement this function")
