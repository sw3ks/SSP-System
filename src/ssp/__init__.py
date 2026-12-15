"""SSP-System research software scaffold."""

from .adaptive import ContrastPerformance, recommend_next_contrast
from .metrics import (
    ContrastSummary,
    accuracy_by_contrast,
    macro_accuracy,
    overall_accuracy,
    summarize_by_contrast,
)
from .models import PracticeResponse
from .scheduling import recommend_with_cold_start
from .serialization import responses_to_csv, responses_to_json

__all__ = [
    "ContrastPerformance",
    "ContrastSummary",
    "PracticeResponse",
    "accuracy_by_contrast",
    "macro_accuracy",
    "overall_accuracy",
    "recommend_next_contrast",
    "recommend_with_cold_start",
    "responses_to_csv",
    "responses_to_json",
    "summarize_by_contrast",
]
