VOWELS = "aeiouyаеєиіїоуюя"


def check_positive_number(value: str) -> int:
    """Перевіряє, що введене значення є цілим додатним числом."""
    if not value.strip().lstrip("-").isdigit():
        raise ValueError(f"'{value}' не є цілим числом")
    number = int(value)
    if number <= 0:
        raise ValueError("Число має бути більшим за нуль")
    return number


def count_vowels(text: str) -> int:
    """Рахує кількість голосних літер у рядку."""
    return sum(1 for letter in text.lower() if letter in VOWELS)


def safe_divide(a: float, b: float) -> float:
    return a / b


def ask_group_size() -> int:
    """Запитує в користувача кількість студентів у групі."""
    answer = input("Скільки студентів у групі? ")
    return check_positive_number(answer)
