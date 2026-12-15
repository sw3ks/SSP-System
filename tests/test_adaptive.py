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


@pytest.mark.parametrize("correct,total", [(True, 2), (1.5, 2), (1, False), (1, 2.0)])
def test_performance_requires_integer_counts(correct, total):
    with pytest.raises(TypeError):
        ContrastPerformance("A", correct, total)


@pytest.mark.parametrize("contrast_id", ["", "   ", None, 12])
def test_contrast_id_must_be_non_empty_text(contrast_id):
    with pytest.raises(ValueError):
        ContrastPerformance(contrast_id, 1, 2)
