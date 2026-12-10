import unittest

from app import Figure


class TestFigure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.created = 0

    @classmethod
    def tearDownClass(cls):
        print(f"\nУсього створено фігур у тестах: {cls.created}")

    def setUp(self):
        self.square = Figure("квадрат", 5)
        TestFigure.created += 1

    def tearDown(self):
        self.square = None

    def test_figure_type(self):
        self.assertEqual("квадрат", self.square.get_figure_type)

    def test_figure_length(self):
        self.assertEqual(5, self.square.get_figure_length)

    def test_angles(self):
        cases = {"квадрат": 4, "прямокутник": 4, "трикутник": 3}
        for figure_type, angles in cases.items():
            with self.subTest(figure=figure_type):
                self.assertEqual(angles, Figure(figure_type, 2).get_angles)

    def test_all_figure_types(self):
        for figure_type in Figure.FIGURES:
            with self.subTest(figure=figure_type):
                figure = Figure(figure_type, 3)
                self.assertEqual(figure_type, figure.get_figure_type)
                self.assertEqual(3, figure.get_figure_length)

    def test_unknown_figure(self):
        with self.assertRaises(AssertionError):
            Figure("коло", 1)

    def test_zero_length(self):
        with self.assertRaises(AssertionError):
            Figure("квадрат", 0)

    def test_negative_length(self):
        with self.assertRaises(AssertionError):
            Figure("трикутник", -4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
