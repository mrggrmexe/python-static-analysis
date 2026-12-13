import os
import shutil
import time
from pathlib import Path
from secrets import token_hex

# Used only to start and stop the bundled test server.
from subprocess import PIPE, Popen, TimeoutExpired  # nosec B404

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, timeout_s: float = 12.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Server exited with code {process.returncode}")
        try:
            response = requests.get("http://127.0.0.1:7000/", timeout=0.5)
        except (requests.ConnectionError, requests.Timeout):
            response = None
        if (
            response is not None
            and response.status_code == 200
            and "Server is online" in response.text
        ):
            return
        time.sleep(0.1)
    raise RuntimeError(f"Server did not start within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        jar_path = project_root / "server" / "HomeTask04Java.jar"
        java = shutil.which("java")
        if not java or not Path(java).is_absolute():
            pytest.fail("A Java runtime on an absolute PATH entry is required")
        # No shell, both the runtime and project JAR have absolute paths.
        process = Popen(  # nosec B603
            [java, "-jar", str(jar_path)],
            cwd=tmp_path_factory.mktemp("server"),
            stdin=PIPE,
            text=True,
        )
        try:
            _wait_for_server(process)
            yield "local-server"
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except TimeoutExpired:
                    process.kill()
                    process.wait()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = token_hex(6)
        password = token_hex(8)
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, password)

        # assert
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = token_hex(6)
        password = token_hex(8)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, password)
        self.client.logout(account)

        # act
        account = self.client.login(login, password)

        # assert
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)
