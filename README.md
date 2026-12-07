# Testing HW6: static analysis and CI

Проект содержит исправленный клиент, тесты, шесть статических проверок и аналитический отчёт в `report.md` и фактический отчёт успешного GitHub Actions в `github-actions-report.md`.

GitHub Actions запускает проверки в порядке: Black, Flake8, когнитивная сложность, Pyrefly, Vulture, Bandit, затем Pytest. Полный фактический вывод публикуется в GitHub Step Summary и artifact `static-analysis-report`.

Локальный запуск:

```sh
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/run_static_analysis.py
```

Системные тесты выбирают свободный локальный порт и запускают на нём Java-сервер.
