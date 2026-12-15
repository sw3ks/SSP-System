"""Descriptive metrics for scored practice responses.

These metrics summarize task performance; they do not establish learning gains.
"""

from collections import Counter
from collections.abc import Iterable

from .models import PracticeResponse


def _validated_responses(
    responses: Iterable[PracticeResponse],
) -> list[PracticeResponse]:
    items = list(responses)
    if any(not isinstance(item, PracticeResponse) for item in items):
        raise TypeError("responses must contain only PracticeResponse values")
    return items


def accuracy_by_contrast(
    responses: Iterable[PracticeResponse],
) -> dict[str, float]:
    """Return observed accuracy per contrast, sorted by contrast ID."""
    totals: dict[str, list[int]] = {}
    for response in _validated_responses(responses):
        counts = totals.setdefault(response.contrast_id, [0, 0])
        counts[1] += 1
        counts[0] += int(response.correct)
    return {
        contrast_id: counts[0] / counts[1]
        for contrast_id, counts in sorted(totals.items())
    }


def overall_accuracy(responses: Iterable[PracticeResponse]) -> float | None:
    """Return the proportion correct, or None when no responses exist."""
    items = _validated_responses(responses)
    if not items:
        return None
    return sum(response.correct for response in items) / len(items)
