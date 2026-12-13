# Статический анализ и CI

Задание 6. Python-клиент для работы со счетами, тесты и Java-сервер для системных проверок.

[Аналитический отчёт](reports/analysis.md) · [Исходные результаты](reports/baseline/README.md) · [Итоговый вывод](reports/final.md) · [GitHub Actions](https://github.com/mrggrmexe/python-static-analysis/actions/workflows/static-analysis.yml)

## Локальный запуск

Нужны Python 3.12 и Java 17 или выше в `PATH`. Системные тесты сами запускают сервер на порту 7000 с временной базой. Для уже запущенного сервера задайте `SERVER_URL`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pip check
```

### Последовательность проверок

```bash
black --check --diff .
flake8 src --extend-ignore=CCR001
flake8 src --select=CCR001 --max-cognitive-complexity=7
pyrefly check
vulture src vulture_whitelist.py
vulture tests vulture_whitelist.py
bandit -r src
bandit -r tests -c bandit-tests.yaml
pytest
```

## Отчёт GitHub Actions

[Workflow](.github/workflows/static-analysis.yml) выполняет эти команды по порядку при `push` и `pull_request`. При ошибке цепочка останавливается, вывод выполненных проверок остаётся в **Summary**. После успешного запуска в **Artifacts** доступен архив `static-analysis-report` с файлом `static-analysis.md`.
