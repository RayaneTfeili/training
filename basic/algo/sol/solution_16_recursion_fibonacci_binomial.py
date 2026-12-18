def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def binomial_coefficient(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        raise ValueError("require n >= 0 and 0 <= k <= n")
    if k == 0 or k == n:
        return 1
    return binomial_coefficient(n - 1, k - 1) + binomial_coefficient(n - 1, k)


def fibonacci_iterative(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")

    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def binomial_coefficient_iterative(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        raise ValueError("require n >= 0 and 0 <= k <= n")

    k = min(k, n - k)
    row = [0] * (k + 1)
    row[0] = 1

    for row_index in range(1, n + 1):
        for column_index in range(min(row_index, k), 0, -1):
            row[column_index] += row[column_index - 1]

    return row[k]


if __name__ == "__main__":
    assert [fibonacci(index) for index in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert binomial_coefficient(5, 2) == 10
    assert binomial_coefficient(7, 0) == 1
    assert binomial_coefficient(7, 7) == 1
    assert [fibonacci_iterative(index) for index in range(8)] == [
        0, 1, 1, 2, 3, 5, 8, 13
    ]
    assert binomial_coefficient_iterative(5, 2) == 10
    assert binomial_coefficient_iterative(20, 10) == 184756
