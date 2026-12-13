from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize(
    "codes, retries, expected",
    [
        ([0], 2, True),
        ([1, 0], 2, True),
        ([1, 1], 1, False),
        ([1], 0, False),
    ],
)
def test_ping_retries_only_after_failure(codes, retries, expected):
    client = ApiClient("http://localhost")
    results = [Mock(returncode=code) for code in codes]
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/bin/ping"),
        patch("ru.hse.client.ApiClient.subprocess.run", side_effect=results) as run,
    ):
        assert client.ping("localhost", retries) is expected
        assert run.call_count == len(codes)
        run.assert_called_with(
            ["/bin/ping", "-c", "1", "localhost"], timeout=5, check=False
        )


@pytest.mark.parametrize("host", ["", "-h", "invalid\x00host"])
def test_ping_rejects_missing_host_and_options(host):
    client = ApiClient("http://localhost")
    with patch("ru.hse.client.ApiClient.subprocess.run") as run:
        assert not client.ping(host, 1)
        run.assert_not_called()


def test_ping_fails_if_system_executable_is_missing():
    client = ApiClient("http://localhost")
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value=None),
        patch("ru.hse.client.ApiClient.subprocess.run") as run,
    ):
        assert not client.ping("localhost", 1)
        run.assert_not_called()


def test_deposit_uses_tls_verification_and_finite_timeouts():
    client = ApiClient("https://example.test")
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.text = "0"
        response = client.deposit("user", 0, 10.0)

    assert response.code == OperationResponse.SUCCEED
    post.assert_called_once_with(
        "https://example.test/account/deposit",
        json={"login": "user", "session": 0, "amount": 10.0},
        timeout=(3.05, 10),
    )


def test_timeout_is_reported_as_connection_error():
    client = ApiClient("https://example.test")
    with patch("ru.hse.client.ApiClient.requests.post", side_effect=requests.Timeout):
        response = client.get_balance("user", 0)

    assert response.code == OperationResponse.CONNECTION_ERROR
