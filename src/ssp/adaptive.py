"""A small, deterministic baseline for selecting phonetic practice items.

This is a teaching/demo component, not a trained AI model or validated learning
algorithm. It ranks contrasts by observed accuracy and sample count only.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ContrastPerformance:
    """Observed performance for one phonetic contrast."""

    contrast_id: str
    correct: int
    total: int

    def __post_init__(self) -> None:
        if not isinstance(self.contrast_id, str) or not self.contrast_id.strip():
            raise ValueError("contrast_id must be a non-empty string")
        if isinstance(self.correct, bool) or not isinstance(self.correct, int):
            raise TypeError("correct must be an integer")
        if isinstance(self.total, bool) or not isinstance(self.total, int):
            raise TypeError("total must be an integer")
        if self.total <= 0:
            raise ValueError("total must be greater than zero")
        if self.correct < 0 or self.correct > self.total:
            raise ValueError("correct must be between zero and total")

    @property
    def accuracy(self) -> float:
        """Return the observed proportion correct, between 0.0 and 1.0."""
        return self.correct / self.total


def recommend_next_contrast(
    performance: list[ContrastPerformance],
) -> str | None:
    """Return the contrast with the lowest observed accuracy.

    Ties are resolved by fewer observations, then lexicographic ID. Returning
    None for an empty list makes the cold-start behavior explicit.
    """
    if not performance:
        return None
    ranked = sorted(performance, key=lambda item: (item.accuracy, item.total, item.contrast_id))
    return ranked[0].contrast_id
