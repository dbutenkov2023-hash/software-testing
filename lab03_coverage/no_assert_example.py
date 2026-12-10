"""Приклад тесту без перевірки результату: покриття росте, але помилку він не знайде."""
from app import Figure


def test_angles_without_assert():
    Figure("квадрат", 1).get_angles
    Figure("трикутник", 1).get_angles
