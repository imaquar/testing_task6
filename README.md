# Testing HW6: static analysis and CI

Проект содержит исправленный клиент, тесты, шесть статических проверок и аналитический отчёт в `report.md`.

GitHub Actions запускает проверки в порядке: Black, Flake8, когнитивная сложность, Pyrefly, Vulture, Bandit, затем Pytest. Полный фактический вывод публикуется в GitHub Step Summary и artifact `static-analysis-report`.

Локальный запуск:

```sh
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/run_static_analysis.py
```

Системные тесты запускают Java-сервер на порту 7000. Если он занят другой программой, эти два теста не смогут проверить сервер проекта.
