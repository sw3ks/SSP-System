"""Portable serialization for minimal, non-identifying response records."""

import csv
import io
import json
from collections.abc import Iterable

from .models import PracticeResponse


def _records(responses: Iterable[PracticeResponse]) -> list[PracticeResponse]:
    items = list(responses)
    if any(not isinstance(item, PracticeResponse) for item in items):
        raise TypeError("responses must contain only PracticeResponse values")
    return items


def responses_to_csv(responses: Iterable[PracticeResponse]) -> str:
    """Serialize responses to CSV while preserving their original order."""
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["contrast_id", "correct", "item_id"])
    for item in _records(responses):
        writer.writerow([
            item.contrast_id,
            "true" if item.correct else "false",
            item.item_id or "",
        ])
    return output.getvalue()


def responses_to_json(responses: Iterable[PracticeResponse]) -> str:
    """Serialize responses as stable, human-readable JSON."""
    payload = [
        {
            "contrast_id": item.contrast_id,
            "correct": item.correct,
            "item_id": item.item_id,
        }
        for item in _records(responses)
    ]
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
