"""Навмисно зламаний тест для демонстрації `pytest -x --tb=short`.

Файл не відповідає шаблону test_*.py, тому під час звичайного запуску
pytest його не збирає. Запуск: pytest broken_demo.py test_figure.py -x --tb=short
"""
from app import Figure


def test_broken_perimeter():
    # помилка в очікуваному значенні: периметр квадрата 5 дорівнює 20, а не 25
    assert Figure("квадрат", 5).perimeter == 25


def test_never_runs_after_first_failure():
    assert Figure("трикутник", 1).perimeter == 3
