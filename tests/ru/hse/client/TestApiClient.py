from subprocess import CompletedProcess
from unittest.mock import patch

import pytest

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
    results = [CompletedProcess(["ping"], code) for code in codes]
    with patch("ru.hse.client.ApiClient.subprocess.run", side_effect=results) as run:
        assert client.ping("localhost", retries) is expected
        assert run.call_count == len(codes)


@pytest.mark.parametrize("host", ["", "-h"])
def test_ping_rejects_missing_host_and_options(host):
    client = ApiClient("http://localhost")
    with patch("ru.hse.client.ApiClient.subprocess.run") as run:
        assert not client.ping(host, 1)
        run.assert_not_called()
