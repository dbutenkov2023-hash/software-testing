# Тестування програмного забезпечення

[![Tests](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/tests.yml/badge.svg)](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/tests.yml)
[![Python application](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/python-app.yml/badge.svg)](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/python-app.yml)
[![Manual workflow](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/manual.yml/badge.svg)](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/manual.yml)

Лабораторні роботи з дисципліни «Тестування ПЗ та К».
Виконав: студент групи КН-41 **Бутенков Денис**.

| № | Тема | Папка |
|---|------|-------|
| 1 | Загальне тестування та unit-тестування | [lab01_unittest](lab01_unittest) |
| 2 | Тестування з бібліотекою pytest | [lab02_pytest](lab02_pytest) |
| 3 | Покриття коду (coverage) | [lab03_coverage](lab03_coverage) |
| 4 | Інтеграційне тестування | [lab04_integration](lab04_integration) |
| 5 | Автоматизація запуску тестів через GitHub Actions | [lab05_github_actions](lab05_github_actions) |

## Запуск

Проєкт налаштовано через `pyproject.toml` (Poetry), команди зібрано в `Makefile`:

```bash
poetry install
make test       # усі лабораторні
make unit       # лише тести з маркером unit
make coverage   # звіт покриття для lab03
```

Кожна лабораторна має власний `app.py`, тому тести запускаються з папки відповідної роботи.
