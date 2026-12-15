"""Deterministic scheduling helpers for the research baseline."""

from collections.abc import Iterable

from .adaptive import ContrastPerformance


def recommend_with_cold_start(
    available_contrasts: Iterable[str],
    performance: Iterable[ContrastPerformance],
) -> str | None:
    """Choose an unobserved contrast first, then the weakest observed one.

    Unobserved candidates are selected lexicographically for reproducibility.
    Once all candidates have observations, lowest accuracy wins; ties prefer
    fewer observations and then contrast ID. This is a transparent baseline,
    not an empirically validated teaching strategy.
    """
    candidates = list(available_contrasts)
    if any(not isinstance(item, str) or not item.strip() for item in candidates):
        raise ValueError("available contrast IDs must be non-empty strings")
    if len(set(candidates)) != len(candidates):
        raise ValueError("available contrast IDs must be unique")

    records = list(performance)
    if any(not isinstance(item, ContrastPerformance) for item in records):
        raise TypeError("performance must contain ContrastPerformance values")

    if not candidates:
        return None

    observed = {item.contrast_id for item in records}
    unseen = sorted(set(candidates) - observed)
    if unseen:
        return unseen[0]

    eligible = [item for item in records if item.contrast_id in candidates]
    if not eligible:
        return sorted(candidates)[0]
    return min(
        eligible,
        key=lambda item: (item.accuracy, item.total, item.contrast_id),
    ).contrast_id
