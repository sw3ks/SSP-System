import pytest

from ssp import ContrastPerformance, recommend_next_contrast


def test_selects_lowest_accuracy():
    items = [
        ContrastPerformance("A", 8, 10),
        ContrastPerformance("B", 5, 10),
        ContrastPerformance("C", 9, 10),
    ]
    assert recommend_next_contrast(items) == "B"


def test_empty_history_returns_none():
    assert recommend_next_contrast([]) is None


def test_tie_prefers_fewer_observations():
    items = [ContrastPerformance("A", 4, 5), ContrastPerformance("B", 8, 10)]
    assert recommend_next_contrast(items) == "A"


def test_invalid_performance_is_rejected():
    with pytest.raises(ValueError):
        ContrastPerformance("A", 6, 5)
