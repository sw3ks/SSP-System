"""Descriptive metrics for scored practice responses.

These metrics summarize task performance; they do not establish learning gains.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from .models import PracticeResponse


def _validated_responses(
    responses: Iterable[PracticeResponse],
) -> list[PracticeResponse]:
    items = list(responses)
    if any(not isinstance(item, PracticeResponse) for item in items):
        raise TypeError("responses must contain only PracticeResponse values")
    return items


@dataclass(frozen=True)
class ContrastSummary:
    """Correct and total response counts for one contrast."""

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
        return self.correct / self.total


def summarize_by_contrast(
    responses: Iterable[PracticeResponse],
) -> list[ContrastSummary]:
    """Return per-contrast counts in stable contrast-ID order."""
    totals: dict[str, list[int]] = {}
    for response in _validated_responses(responses):
        counts = totals.setdefault(response.contrast_id, [0, 0])
        counts[1] += 1
        counts[0] += int(response.correct)
    return [
        ContrastSummary(contrast_id, counts[0], counts[1])
        for contrast_id, counts in sorted(totals.items())
    ]


def accuracy_by_contrast(
    responses: Iterable[PracticeResponse],
) -> dict[str, float]:
    """Return observed accuracy per contrast, sorted by contrast ID."""
    return {
        item.contrast_id: item.accuracy
        for item in summarize_by_contrast(responses)
    }


def overall_accuracy(responses: Iterable[PracticeResponse]) -> float | None:
    """Return the proportion correct, or None when no responses exist."""
    items = _validated_responses(responses)
    if not items:
        return None
    return sum(response.correct for response in items) / len(items)


def macro_accuracy(responses: Iterable[PracticeResponse]) -> float | None:
    """Return the unweighted mean of per-contrast accuracies.

    Unlike overall accuracy, each represented contrast contributes equally,
    regardless of its number of recorded responses.
    """
    summaries = summarize_by_contrast(responses)
    if not summaries:
        return None
    return sum(item.accuracy for item in summaries) / len(summaries)
