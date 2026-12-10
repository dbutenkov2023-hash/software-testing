import pytest

from app import Figure


@pytest.fixture
def length():
    return 10


@pytest.fixture
def square(length):
    return Figure("квадрат", length)


@pytest.fixture(scope="module")
def allowed_figures():
    print("\n[fixture] allowed_figures створено один раз для модуля")
    return tuple(Figure.FIGURES)


@pytest.fixture
def report_file(tmp_path):
    path = tmp_path / "figures.txt"
    path.write_text("квадрат;10\n", encoding="utf-8")
    yield path
    path.unlink()
