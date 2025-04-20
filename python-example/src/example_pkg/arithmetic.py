def add(a: int, b: int) -> int:
    """Return a + b.

    Args:
        a: first integer
        b: second integer

    Returns:
        Sum of a and b.
    """
    return a + b

def divide(a: float, b: float) -> float:
    """Return a / b.

    Raises:
        ValueError: if b == 0.
    """
    if b == 0:
        raise ValueError("denominator must not be zero")
    return a / b
