from math import sqrt
from typing import Iterable, Sequence, List, Callable

Vector = Sequence[float]


def _ensure_equal_length(a: Vector, b: Vector) -> None:
    if len(a) != len(b):
        raise ValueError("Vectors must have the same length for this operation.")


class VectorOps:
    """Basic helpers for vector transformations."""

    def __init__(self, source: Vector):
        self._baseline = list(source)

    def baseline(self) -> List[float]:
        """Return a mutable copy of the current baseline vector."""
        return list(self._baseline)

    @staticmethod
    def normalize(values: Vector) -> List[float]:
        """Normalize a vector safely even if it is zero-length."""
        total = sqrt(sum(val * val for val in values))
        if total == 0:
            return [0.0 for _ in values]
        return [val / total for val in values]

    @staticmethod
    def dot(a: Vector, b: Vector) -> float:
        """Compute a dot product between two equal-length vectors."""
        _ensure_equal_length(a, b)
        return sum(x * y for x, y in zip(a, b))

    @staticmethod
    def blend(a: Vector, b: Vector, ratio: float) -> List[float]:
        """Interpolate between two vectors using a ratio between 0 and 1."""
        _ensure_equal_length(a, b)
        return [x * (1 - ratio) + y * ratio for x, y in zip(a, b)]

    def update(self, values: Iterable[float]) -> None:
        """Replace the baseline vector with a new sequence."""
        self._baseline = list(values)

    def pipeline(self, processors: Iterable[Callable[[Vector], Vector]]) -> List[float]:
        """Run a chain of transformations where each processor receives the latest vector."""
        current = self._baseline
        for step in processors:
            current = step(current)
        return list(current)
