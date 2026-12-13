"""Static references for Vulture. See reports/vulture/README.md."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from unittest import mock

    from ru.hse.client.ApiClient import ApiClient
    from ru.hse.client.Client import Client
    from ru.hse.OperationResponse import OperationResponse

    from tests.ru.hse.client.TestServerClientSystem import TestServerClientSystem

    # Public entry points and a response used by tests outside src/.
    Client
    ApiClient.ping
    OperationResponse.SUCCEED_RESPONSE

    # unittest.mock reads these attributes when a mock is called.
    mock.Mock.return_value
    mock.Mock.side_effect

    # pytest invokes this module-scoped fixture via autouse=True.
    TestServerClientSystem.server_for_tests
