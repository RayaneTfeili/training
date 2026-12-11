"""Exercice 16 : récursivité, Fibonacci et coefficient binomial.

1. Écris fibonacci(n) de manière récursive. Renvoie F_n avec F_0 = 0,
   F_1 = 1 et F_n = F_(n - 1) + F_(n - 2). Lève ValueError si n < 0.
2. Écris binomial_coefficient(n, k) de manière récursive avec la formule de
   Pascal : C(n, k) = C(n - 1, k - 1) + C(n - 1, k). Les cas de base sont
   C(n, 0) = C(n, n) = 1. Lève ValueError si k < 0 ou k > n.

Bonus, sans récursivité :
3. Implémente fibonacci_iterative(n).
4. Implémente binomial_coefficient_iterative(n, k) par programmation
   dynamique, en utilisant une mémoire supplémentaire proportionnelle à k.

Fibonacci récursif naïf est volontairement moins efficace que sa version
itérative; limite ses tests à de petites valeurs de n.
"""


def fibonacci(n: int) -> int:
    raise NotImplementedError("À implémenter récursivement")


def binomial_coefficient(n: int, k: int) -> int:
    raise NotImplementedError("À implémenter récursivement")


def fibonacci_iterative(n: int) -> int:
    raise NotImplementedError("Bonus : à implémenter sans récursivité")


def binomial_coefficient_iterative(n: int, k: int) -> int:
    raise NotImplementedError("Bonus : à implémenter sans récursivité")
