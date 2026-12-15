import pytest

from ssp.metrics import accuracy_by_contrast, overall_accuracy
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
