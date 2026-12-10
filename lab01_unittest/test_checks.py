import unittest
from unittest.mock import patch

from checks import ask_group_size, check_positive_number, count_vowels, safe_divide


class TestCheckPositiveNumber(unittest.TestCase):
    def test_correct_number(self):
        self.assertEqual(25, check_positive_number("25"))

    def test_number_with_spaces(self):
        self.assertEqual(7, check_positive_number(" 7 "))

    def test_wrong_values(self):
        for value in ["0", "-3", "abc", "", "2.5"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    check_positive_number(value)


class TestCountVowels(unittest.TestCase):
    def test_latin_word(self):
        self.assertEqual(2, count_vowels("python"))

    def test_upper_case(self):
        self.assertEqual(3, count_vowels("TESTING IS"))

    def test_empty_string(self):
        self.assertEqual(0, count_vowels(""))

    def test_digits_only(self):
        self.assertEqual(0, count_vowels("2026"))

    def test_ukrainian_letters(self):
        self.assertEqual(4, count_vowels("Тестування"))

    def test_ukrainian_special_vowels(self):
        self.assertEqual(4, count_vowels("їжак єнот"))


class TestSafeDivide(unittest.TestCase):
    def test_divide(self):
        self.assertAlmostEqual(2.5, safe_divide(5, 2))

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            safe_divide(1, 0)


class TestAskGroupSize(unittest.TestCase):
    @patch("builtins.input", return_value="28")
    def test_correct_answer(self, mock_input):
        self.assertEqual(28, ask_group_size())
        mock_input.assert_called_once_with("Скільки студентів у групі? ")

    @patch("builtins.input", return_value="багато")
    def test_wrong_answer(self, mock_input):
        with self.assertRaises(ValueError):
            ask_group_size()


if __name__ == "__main__":
    unittest.main(verbosity=2)
