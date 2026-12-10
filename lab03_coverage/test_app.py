import pytest

from app import Figure, main


@pytest.mark.parametrize(
    ("figure_type", "expected_angles"),
    [("квадрат", 4), ("прямокутник", 4), ("трикутник", 3)],
    ids=["square", "rectangle", "triangle"],
)
def test_get_angles(figure_type, expected_angles):
    assert Figure(figure_type, 1).get_angles == expected_angles


@pytest.mark.parametrize(
    ("length", "expected"),
    [(1, "мала"), (9, "мала"), (10, "середня"), (99, "середня"), (100, "велика")],
)
def test_size_group(length, expected):
    assert Figure("квадрат", length).size_group == expected


def test_invalid_length():
    with pytest.raises(AssertionError):
        Figure("квадрат", 0)


def test_invalid_type():
    with pytest.raises(AssertionError):
        Figure("коло", 1)


def test_unknown_type_uses_fallback():
    figure = Figure("квадрат", 1)
    figure.type = "коло"
    assert figure.get_angles == 0


def test_main_prints_all_figures(capsys):
    main()
    lines = capsys.readouterr().out.strip().split("\n")
    assert lines == ["квадрат 4 мала", "прямокутник 4 мала", "трикутник 3 мала"]
