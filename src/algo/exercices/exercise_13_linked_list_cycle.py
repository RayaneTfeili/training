"""Exercise 13: Detect a cycle in a linked list.

Implement has_cycle(head), which returns True if the list contains a cycle.
Aim for O(n) time and O(1) extra space.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def has_cycle(head: Optional[ListNode]) -> bool:
    raise NotImplementedError("Implement this function")
