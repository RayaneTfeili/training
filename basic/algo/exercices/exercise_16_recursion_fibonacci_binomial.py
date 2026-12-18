"""Exercise 16: Recursion, Fibonacci, and the binomial coefficient.

1. Write fibonacci(n) recursively. Return F_n where F_0 = 0, F_1 = 1, and
   F_n = F_(n - 1) + F_(n - 2). Raise ValueError if n < 0.
2. Write binomial_coefficient(n, k) recursively using Pascal's formula:
   C(n, k) = C(n - 1, k - 1) + C(n - 1, k). The base cases are
   C(n, 0) = C(n, n) = 1. Raise ValueError if k < 0 or k > n.

Bonus, without recursion:
3. Implement fibonacci_iterative(n).
4. Implement binomial_coefficient_iterative(n, k) using dynamic programming
   with extra space proportional to k.

Naive recursive Fibonacci is intentionally less efficient than its iterative
version; test it only with small values of n.
"""


def fibonacci(n: int) -> int:
    raise NotImplementedError("Implement this recursively")


def binomial_coefficient(n: int, k: int) -> int:
    raise NotImplementedError("Implement this recursively")


def fibonacci_iterative(n: int) -> int:
    raise NotImplementedError("Bonus: implement this without recursion")


def binomial_coefficient_iterative(n: int, k: int) -> int:
    raise NotImplementedError("Bonus: implement this without recursion")
