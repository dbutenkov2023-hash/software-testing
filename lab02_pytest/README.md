# Звіт до роботи
## Тема: Тестування з бібліотекою pytest
### Мета роботи: навчитися писати тести у вигляді функцій pytest, використовувати параметризацію, fixtures, маркери та корисні параметри запуску.

Виконав: студент групи КН-41 Бутенков Денис

---
### Виконання роботи

**Встановлення pytest**

```bash
pip install pytest
# або в Poetry-проєкті
poetry add --group dev pytest
```

**Файли роботи**

| Файл | Що містить |
|------|-----------|
| `app.py` | клас `Figure` з властивістю `perimeter` і методом `describe()` |
| `conftest.py` | спільні fixtures: `length`, `square`, `allowed_figures`, `report_file` |
| `test_figure.py` | 22 тести |
| `broken_demo.py` | навмисно зламаний тест для демонстрації `-x --tb=short` |

**Команди запуску**

```bash
cd lab02_pytest
pytest -v
pytest test_figure.py::test_triangle_type -v
pytest -m unit -v
pytest --collect-only -q
pytest broken_demo.py test_figure.py -x --tb=short
```

1. **Результат запуску з `-v`.** Зібрано 22 тести, усі пройшли (`22 passed`). Запуск виконано в GitHub Actions на Python 3.12, pytest 9.2:

    ![pytest -v](pictures/01_pytest_v.jpg)

2. **Параметризація.** `test_allowed_figure` виконується для кожної фігури зі списку `Figure.FIGURES`. `test_perimeter` перевіряє три пари «фігура – довжина – очікуваний периметр». Також параметризовано неправильні типи (`коло`, `ромб`, порожній рядок, `Квадрат` з великої літери) та неправильні довжини (`0`, `-1`, `-100`). Щоб у звіті не було екранованих українських назв, для параметрів задано `ids` (`square`, `rectangle`, `triangle`):
    ```python
    @pytest.mark.parametrize("figure_type", Figure.FIGURES, ids=["square", "rectangle", "triangle"])
    def test_allowed_figure(figure_type):
        assert Figure(figure_type, 1).type == figure_type
    ```

3. **Fixtures.** У `conftest.py` fixture `square` залежить від fixture `length`, яка повертає 10. Тест `test_square_from_fixture` отримує квадрат зі стороною 10 і перевіряє тип, довжину та периметр 40. У `test_length_fixture_is_reused` обидві fixtures запитуються одночасно: pytest не створює `length` двічі, а використовує той самий результат.
    ```python
    @pytest.fixture
    def length():
        return 10

    @pytest.fixture
    def square(length):
        return Figure("квадрат", length)
    ```
    Fixture `report_file` створює тимчасовий файл через вбудовану `tmp_path` і після `yield` видаляє його. Також використано вбудовані fixtures `capsys` (перевірка тексту, який виводить `describe()`) і `monkeypatch` (тимчасова заміна списку `FIGURES`).

4. **Fixture зі `scope="module"`.** `allowed_figures` створюється один раз для всього модуля й використовується у двох тестах: `test_allowed_figures_count` і `test_allowed_figures_contain_square`.

5. **Маркери.** Маркер `unit` додано до двох тестів і зареєстровано в `pyproject.toml`:
    ```toml
    [tool.pytest.ini_options]
    markers = [
        "unit: швидкі юніт-тести",
        "slow: повільні тести",
        "integration: інтеграційні тести",
    ]
    ```
    Команда `pytest -m unit -v` запустила тільки їх: `2 passed, 20 deselected`.

6. **Навмисно зламаний тест.** У `broken_demo.py` тест очікує, що периметр квадрата зі стороною 5 дорівнює 25 (правильно 20). Запуск `pytest broken_demo.py test_figure.py -x --tb=short` зібрав 24 тести, але зупинився після першої помилки (`stopping after 1 failures`, `1 failed`), тому решта тестів не запускалася. Параметр `--tb=short` скоротив traceback до одного рядка з файлом і номером рядка та самого порівняння `assert 20 == 25`. Файл не відповідає шаблону `test_*.py`, тому під час звичайного `pytest -v` не збирається і не ламає основний набір.

    ![marker unit та -x --tb=short](pictures/02_marker_and_broken.jpg)

7. **Різниця між `unittest.TestCase` і pytest.** У `unittest` тести – це методи класу, що наслідує `TestCase`, перевірки робляться спеціальними методами (`assertEqual`, `assertRaises`), а підготовка даних – через `setUp`. У pytest тест – це звичайна функція з назвою `test_*`, для перевірки достатньо звичайного `assert` (pytest сам показує, які значення порівнювалися), підготовка даних виконується через fixtures, а параметризація і маркери вбудовані. Pytest уміє запускати й тести, написані на `unittest`.

### Висновок
У роботі написав 22 тести на pytest. Використав параметризацію для всіх дозволених і неправильних значень, fixtures із залежностями, `scope="module"` і `yield`, вбудовані fixtures `tmp_path`, `capsys`, `monkeypatch`, а також власний маркер `unit`. На прикладі зламаного тесту побачив, як `-x` зупиняє запуск після першої помилки, а `--tb=short` робить звіт коротшим.
