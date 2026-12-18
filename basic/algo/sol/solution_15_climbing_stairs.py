def climbing_stairs(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1

    two_steps_back = 1
    one_step_back = 1
    for _ in range(2, n + 1):
        two_steps_back, one_step_back = (
            one_step_back,
            two_steps_back + one_step_back,
        )

    return one_step_back


if __name__ == "__main__":
    assert climbing_stairs(0) == 1
    assert climbing_stairs(1) == 1
    assert climbing_stairs(5) == 8
    try:
        climbing_stairs(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("a negative number of stairs should be rejected")
