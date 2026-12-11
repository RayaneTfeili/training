"""Exercice 13 : détecter un cycle dans une liste chaînée.

Implémente has_cycle(head), qui renvoie True si la liste contient un cycle.
Vise O(n) en temps et O(1) mémoire supplémentaire.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ListNode:
    value: int
    next: Optional[ListNode] = None


def has_cycle(head: Optional[ListNode]) -> bool:
    raise NotImplementedError("À implémenter")
