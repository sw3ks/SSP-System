import pytest

from ssp.models import PracticeResponse


def test_response_accepts_minimal_fields():
    assert PracticeResponse("vowel_pair_1", True).correct is True


def test_response_accepts_optional_item_id():
    response = PracticeResponse("vowel_pair_1", False, "item-03")
    assert response.item_id == "item-03"


@pytest.mark.parametrize("value", [1, "yes", None])
def test_correct_requires_boolean(value):
    with pytest.raises(TypeError):
        PracticeResponse("contrast", value)


@pytest.mark.parametrize("value", ["", " ", None, 7])
def test_contrast_id_requires_non_empty_string(value):
    with pytest.raises(ValueError):
        PracticeResponse(value, True)


@pytest.mark.parametrize("value", ["", " ", 7])
def test_item_id_must_be_none_or_non_empty_string(value):
    with pytest.raises(ValueError):
        PracticeResponse("contrast", True, value)


def test_response_is_immutable():
    response = PracticeResponse("contrast", True)
    with pytest.raises(AttributeError):
        response.correct = False
