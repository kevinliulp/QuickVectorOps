from typing import Sequence


def pretty_print(vector: Sequence[float], precision: int = 3) -> str:
    """Return a consistent string representation for logging."""
    fmt = f"{{:.{precision}f}}"
    return "[" + ", ".join(fmt.format(value) for value in vector) + "]"


def describe_dot(a: Sequence[float], b: Sequence[float], value: float) -> str:
    return f"Dot({pretty_print(a)}, {pretty_print(b)}) = {value:.3f}"
