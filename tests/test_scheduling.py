import pytest

from ssp import ContrastPerformance
from ssp.scheduling import recommend_with_cold_start


def test_empty_candidates_return_none():
    assert recommend_with_cold_start([], []) is None


def test_unobserved_contrast_is_selected_before_repetition():
    assert recommend_with_cold_start(
        ["B", "A"],
        [ContrastPerformance("B", 1, 2)],
    ) == "A"


def test_unseen_choice_is_deterministic():
    assert recommend_with_cold_start(["C", "A", "B"], []) == "A"


def test_weakest_observed_contrast_is_selected_after_cold_start():
    assert recommend_with_cold_start(
        ["A", "B"],
        [ContrastPerformance("A", 8, 10), ContrastPerformance("B", 3, 10)],
    ) == "B"


def test_out_of_scope_history_is_ignored():
    assert recommend_with_cold_start(
        ["A"],
        [ContrastPerformance("other", 0, 1)],
    ) == "A"


def test_duplicate_candidates_are_rejected():
    with pytest.raises(ValueError):
        recommend_with_cold_start(["A", "A"], [])


def test_invalid_candidates_are_rejected():
    with pytest.raises(ValueError):
        recommend_with_cold_start([" "], [])


def test_wrong_performance_type_is_rejected():
    with pytest.raises(TypeError):
        recommend_with_cold_start(["A"], [("A", 1, 2)])
