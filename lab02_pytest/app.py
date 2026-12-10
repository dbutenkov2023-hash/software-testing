class Figure:
    FIGURES = ["квадрат", "прямокутник", "трикутник"]

    def __init__(self, figure_type: str, length: int) -> None:
        assert length > 0, "Довжина має бути більшою за 0!"
        assert figure_type in self.FIGURES, "Невідомий тип фігури"
        self.type = figure_type
        self.length = length

    @property
    def get_figure_length(self) -> int:
        return self.length

    @property
    def perimeter(self) -> int:
        """Периметр фігури з однаковими сторонами довжиною length."""
        sides = 3 if self.type == "трикутник" else 4
        return sides * self.length

    def describe(self) -> None:
        print(f"{self.type}, сторона {self.length}, периметр {self.perimeter}")
