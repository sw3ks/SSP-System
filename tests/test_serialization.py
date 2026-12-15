import json

import pytest

from ssp.models import PracticeResponse
from ssp.serialization import responses_to_csv, responses_to_json


def test_csv_has_header_and_preserves_order():
    result = responses_to_csv([
        PracticeResponse("contrast_B", True, "item-2"),
        PracticeResponse("contrast_A", False),
    ])
    assert result.splitlines() == [
        "contrast_id,correct,item_id",
        "contrast_B,true,item-2",
        "contrast_A,false,",
    ]


def test_csv_escapes_commas_and_quotes():
    result = responses_to_csv([PracticeResponse("contrast, A", True, 'item "1"')])
    assert '"contrast, A"' in result
    assert '"item ""1"""' in result


def test_json_is_readable_and_round_trips_values():
    result = responses_to_json([PracticeResponse("контраст", False, "item-1")])
    assert json.loads(result) == [{
        "contrast_id": "контраст",
        "correct": False,
        "item_id": "item-1",
    }]


def test_empty_exports_are_well_formed():
    assert responses_to_csv([]) == "contrast_id,correct,item_id\n"
    assert json.loads(responses_to_json([])) == []


def test_export_rejects_untyped_values():
    with pytest.raises(TypeError):
        responses_to_json([{"contrast_id": "A"}])
