import pytest

from ssp.metrics import (
    accuracy_by_contrast,
    macro_accuracy,
    overall_accuracy,
    summarize_by_contrast,
)
from ssp.models import PracticeResponse


def test_accuracy_by_contrast_aggregates_and_sorts():
    responses = [
        PracticeResponse("B", True),
        PracticeResponse("A", False),
        PracticeResponse("B", True),
        PracticeResponse("A", True),
    ]
    assert accuracy_by_contrast(responses) == {"A": 0.5, "B": 1.0}


def test_accuracy_by_contrast_accepts_generators():
    responses = (PracticeResponse("A", value) for value in [True, False])
    assert accuracy_by_contrast(responses) == {"A": 0.5}


def test_empty_accuracy_by_contrast_is_empty_mapping():
    assert accuracy_by_contrast([]) == {}


def test_overall_accuracy():
    assert overall_accuracy([
        PracticeResponse("A", True),
        PracticeResponse("B", False),
        PracticeResponse("B", True),
    ]) == pytest.approx(2 / 3)


def test_overall_accuracy_is_none_for_empty_input():
    assert overall_accuracy([]) is None


def test_metrics_reject_untyped_values():
    with pytest.raises(TypeError):
        overall_accuracy([{"contrast_id": "A", "correct": True}])


def test_per_contrast_summary_includes_counts():
    result = summarize_by_contrast([
        PracticeResponse("B", True),
        PracticeResponse("A", False),
        PracticeResponse("B", False),
        PracticeResponse("B", True),
    ])
    assert [(item.contrast_id, item.correct, item.total) for item in result] == [
        ("A", 0, 1),
        ("B", 2, 3),
    ]


def test_macro_accuracy_weights_contrasts_equally():
    responses = [
        PracticeResponse("A", True),
        PracticeResponse("A", True),
        PracticeResponse("A", True),
        PracticeResponse("B", False),
    ]
    assert overall_accuracy(responses) == 0.75
    assert macro_accuracy(responses) == 0.5


def test_macro_accuracy_is_none_for_empty_input():
    assert macro_accuracy([]) is None


def test_contrast_summary_rejects_zero_total():
    from ssp.metrics import ContrastSummary

    with pytest.raises(ValueError):
        ContrastSummary("A", 0, 0)


def test_contrast_summary_rejects_invalid_counts():
    from ssp.metrics import ContrastSummary

    with pytest.raises(ValueError):
        ContrastSummary("A", 4, 3)
