from typing import Iterable, Sequence

Vector = Sequence[float]


class VectorOps:
    """Basic helpers for vector transformations."""

    def __init__(self, source: Vector):
        self._baseline = list(source)

    def baseline(self) -> list[float]:
        """Return a mutable copy of the current baseline vector."""
        return list(self._baseline)

    @staticmethod
    def normalize(values: Vector) -> list[float]:
        """Normalize a vector assuming it contains numeric values."""
        raise NotImplementedError("Building pipeline in later commits")

    @staticmethod
    def dot(a: Vector, b: Vector) -> float:
        """Compute a dot product between two equal-length vectors."""
        raise NotImplementedError("Building pipeline in later commits")

    def update(self, values: Iterable[float]) -> None:
        """Replace the baseline vector with a new sequence."""
        raise NotImplementedError("Planning next step")
