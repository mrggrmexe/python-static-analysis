# Итоговый локальный прогон

Код из `fcf12b6`. macOS arm64, Python 3.12.9, Java 25.0.4.1. Команды взяты из workflow. Путь к проекту заменён на `.`.

## `black --check --diff .`

Код возврата **0**

    All done! ✨ 🍰 ✨
    19 files would be left unchanged.

## `flake8 src --extend-ignore=CCR001`

Код возврата **0**

Команда не вывела сообщений.

## `flake8 src --select=CCR001 --max-cognitive-complexity=7`

Код возврата **0**

Команда не вывела сообщений.

## `pyrefly check`

Код возврата **0**

     INFO Checking project configured at `./pyrefly.toml`
     INFO 0 errors

## `vulture src vulture_whitelist.py`

Код возврата **0**

Команда не вывела сообщений.

## `vulture tests vulture_whitelist.py`

Код возврата **0**

Команда не вывела сообщений.

## `bandit -r src`

Код возврата **0**

    [main]  INFO    profile include tests: None
    [main]  INFO    profile exclude tests: None
    [main]  INFO    cli include tests: None
    [main]  INFO    cli exclude tests: None
    [main]  INFO    running on Python 3.12.9
    Run started:2026-12-13 20:22:05.545142+00:00

    Test results:
        No issues identified.

    Code scanned:
        Total lines of code: 512
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

    Run metrics:
        Total issues (by severity):
            Undefined: 0
            Low: 0
            Medium: 0
            High: 0
        Total issues (by confidence):
            Undefined: 0
            Low: 0
            Medium: 0
            High: 0
    Files skipped (0):

## `bandit -r tests -c bandit-tests.yaml`

Код возврата **0**

    [main]  INFO    profile include tests: None
    [main]  INFO    profile exclude tests: None
    [main]  INFO    cli include tests: None
    [main]  INFO    cli exclude tests: None
    [main]  INFO    using config: bandit-tests.yaml
    [main]  INFO    running on Python 3.12.9
    Run started:2026-12-13 20:22:05.702089+00:00

    Test results:
        No issues identified.

    Code scanned:
        Total lines of code: 1376
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

    Run metrics:
        Total issues (by severity):
            Undefined: 0
            Low: 0
            Medium: 0
            High: 0
        Total issues (by confidence):
            Undefined: 0
            Low: 0
            Medium: 0
            High: 0
    Files skipped (0):

## `pytest`

Код возврата **0**

    ============================= test session starts ==============================
    platform darwin -- Python 3.12.9, pytest-8.1.1, pluggy-1.7.0
    rootdir: .
    configfile: pytest.ini
    testpaths: tests
    plugins: platformdirs-4.14.10
    collected 90 items

    tests/ru/hse/TestOperationResponse.py .....                              [  5%]
    tests/ru/hse/client/TestApiClient.py ..........                          [ 16%]
    tests/ru/hse/client/TestServerClientSystem.py ..                         [ 18%]
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py ................ [ 36%]
    ..                                                                       [ 38%]
    tests/ru/hse/client/TestServerlessAccountModuleData.py ................. [ 57%]
                                                                             [ 57%]
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py ............  [ 71%]
    tests/ru/hse/client/TestServerlessClientIntegrationData.py ............. [ 85%]
    .............                                                            [100%]

    ============================== 90 passed in 5.96s ==============================
