"""Exercice 12 : inverser une liste chaînée simplement.

Implémente reverse_linked_list(head), qui inverse les liens et renvoie la
nouvelle tête. Utilise O(1) mémoire supplémentaire.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    raise NotImplementedError("À implémenter")
