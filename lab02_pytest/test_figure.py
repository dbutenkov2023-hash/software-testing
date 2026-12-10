import pytest

from app import Figure


@pytest.mark.unit
def test_triangle_type():
    assert Figure("трикутник", 4).type == "трикутник"


@pytest.mark.unit
def test_square_perimeter():
    assert Figure("квадрат", 3).perimeter == 12


@pytest.mark.parametrize("figure_type", Figure.FIGURES, ids=["square", "rectangle", "triangle"])
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.mark.parametrize(
    ("figure_type", "length", "expected"),
    [("квадрат", 5, 20), ("прямокутник", 2, 8), ("трикутник", 4, 12)],
    ids=["square", "rectangle", "triangle"],
)
def test_perimeter(figure_type, length, expected):
    assert Figure(figure_type, length).perimeter == expected


def test_square_from_fixture(square):
    assert square.type == "квадрат"
    assert square.get_figure_length == 10
    assert square.perimeter == 40


def test_length_fixture_is_reused(square, length):
    assert square.get_figure_length == length


def test_allowed_figures_count(allowed_figures):
    assert len(allowed_figures) == 3


def test_allowed_figures_contain_square(allowed_figures):
    assert "квадрат" in allowed_figures


@pytest.mark.parametrize(
    "figure_type", ["коло", "ромб", "", "Квадрат"], ids=["circle", "rhombus", "empty", "capital"]
)
def test_invalid_figure(figure_type):
    with pytest.raises(AssertionError, match="Невідомий тип"):
        Figure(figure_type, 1)


@pytest.mark.parametrize("length", [0, -1, -100])
def test_invalid_length(length):
    with pytest.raises(AssertionError, match="більшою за 0"):
        Figure("квадрат", length)


def test_report_file(report_file):
    name, side = report_file.read_text(encoding="utf-8").strip().split(";")
    assert Figure(name, int(side)).perimeter == 40


def test_describe_output(capsys):
    Figure("трикутник", 2).describe()
    assert capsys.readouterr().out == "трикутник, сторона 2, периметр 6\n"


def test_monkeypatch_figures(monkeypatch):
    monkeypatch.setattr(Figure, "FIGURES", ["квадрат", "коло"])
    assert Figure("коло", 1).type == "коло"
