import pytest

from ru.hse.OperationResponse import OperationResponse


def test_nested_response_preserves_delimiters_in_string_body():
    response = OperationResponse.from_string("4|3|5|1|left|right")

    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert isinstance(response.body, OperationResponse)
    assert response.body.code == OperationResponse.UNDEFINED_ERROR
    assert response.body.body == "left|right"


@pytest.mark.parametrize("payload", ["10", "9|unknown", "2|invalid"])
def test_invalid_payload_returns_error(payload):
    response = OperationResponse.from_string(f"0|{payload}")

    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == payload


def test_string_with_nested_response():
    inner = OperationResponse(OperationResponse.UNDEFINED_ERROR, "details")
    response = OperationResponse(OperationResponse.SUCCEED, inner)

    assert str(response) == "SUCCEED[UNDEFINED ERROR[details]]"
