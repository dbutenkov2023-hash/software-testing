# Звіт до роботи
## Тема: Автоматизація тестування з GitHub Actions
### Мета роботи: навчитися створювати workflow у GitHub Actions, запускати в ньому скрипти та тести, використовувати ручний запуск з параметрами, розклад, умови `if` і залежні jobs.

Виконав: студент групи КН-41 Бутенков Денис

---
### Виконання роботи

У репозиторії є три workflow (папка `.github/workflows`):

| Файл | Назва | Коли запускається | Що робить |
|------|-------|-------------------|-----------|
| `python-app.yml` | Python application | push і pull request у `main` | створено з шаблону GitHub, запускає `lab.py` і тести попередніх робіт |
| `tests.yml` | Tests | push і pull request у `main` | окремий job для кожної з робіт 01–04 |
| `manual.yml` | Manual workflow | вручну (`workflow_dispatch`) і за розкладом | привітання з параметром і другий job, залежний від першого |

![Список workflow](pictures/01_workflows.jpg)

На знімку видно історію запусків: червоні запуски `Tests #1` і `Python application #3` – це запуски до виправлення функції `count_vowels` у першій роботі, після виправлення всі запуски зелені.

1. **Workflow з шаблону.** На вкладці **Actions** обрав шаблон **Python application**, GitHub створив файл `.github/workflows/python-app.yml`. У шаблоні змінив версію Python на 3.12, додав встановлення `flask` і два кроки:
    ```yaml
    - name: Run Python
      run: |
        python ./lab05_github_actions/lab.py
    - name: Run tests of previous labs
      run: |
        cd lab01_unittest && python -m unittest && cd ..
        cd lab02_pytest && pytest -q && cd ..
        cd lab04_integration && pytest -q
    ```
    Скрипт `lab.py` виводить версію Python, час запуску і список лабораторних робіт. Перший запуск з незміненим шаблоном завершився помилкою: крок `pytest` у корені репозиторію знаходив тестові файли з однаковими назвами в різних папках. Тому тести запускаються окремо в кожній папці.

    ![Python application](pictures/06_python_application.jpg)

2. **Ручний запуск з параметром.** Workflow `manual.yml` має параметр `name` зі значенням за замовчуванням `Executer`:
    ```yaml
    on:
      workflow_dispatch:
        inputs:
          name:
            description: "Кого привітати"
            required: true
            default: "Executer"
            type: string
      schedule:
        - cron: "20 8 * * 3"
    ```
    Крок привітання виконується тільки під час ручного запуску і тільки тоді, коли ім'я змінено:
    ```yaml
    - name: Send greeting
      if: github.event_name == 'workflow_dispatch' && inputs.name != 'Executer'
      run: echo "Hello ${{ inputs.name }}"
    ```
    Розклад `20 8 * * 3` означає запуск щосереди о 08:20 за UTC. Під час запуску за розкладом `github.event_name` дорівнює `schedule`, тому крок привітання пропускається.

3. **Результат ручних запусків.** Запуск №1 зі значенням за замовчуванням `Executer` – крок `Send greeting` пропущено (сіра іконка):

    ![Привітання пропущено](pictures/04_greeting_skipped.jpg)

    Запуск №2 з іменем `Денис` – крок виконався і вивів `Hello Денис`:

    ![Привітання з параметром](pictures/03_greeting_with_input.jpg)

4. **Два jobs і `needs`.** Другий job `Labs info job` має `needs: greeting`, тому запускається тільки після успішного завершення `Greeting job`. На схемі запуску видно лінію, яка з'єднує їх:

    ![Два jobs](pictures/02_manual_two_jobs.jpg)

    Другий job завантажує репозиторій, показує папки робіт (`ls -d lab*`) і запускає `lab.py`:

    ![Labs info job](pictures/05_labs_job.jpg)

5. **Workflow з тестами.** У `tests.yml` для кожної роботи окремий job: `python -m unittest -v` для першої, `pytest -v`, `-m unit` і демонстрація `-x --tb=short` для другої, вимірювання покриття з порогом 90 % і збереженням HTML/XML звітів як артефакту для третьої, `pytest -m integration -v` для четвертої. Знімки з результатами є у звітах відповідних робіт.

6. **Badges.** У головний `README.md` репозиторію додано значки стану всіх трьох workflow:
    ```markdown
    ![Tests](https://github.com/dbutenkov2023-hash/software-testing/actions/workflows/tests.yml/badge.svg)
    ```

**Пояснення понять**

* **Workflow** – автоматизований процес, описаний у YAML-файлі в `.github/workflows`.
* **Event** (`on`) – подія, яка запускає workflow: `push`, `pull_request`, `workflow_dispatch` (ручний запуск), `schedule` (розклад).
* **Job** – набір кроків, що виконуються на одній віртуальній машині (`runs-on: ubuntu-latest`). Різні jobs за замовчуванням виконуються паралельно, а `needs` задає порядок.
* **Step** – окремий крок: готова дія (`uses: actions/checkout@v4`) або команда (`run`).
* **Runner** – машина GitHub, на якій виконується job.

### Висновок
Налаштував три workflow у GitHub Actions: з шаблону Python application, з тестами всіх попередніх робіт і ручний workflow з параметром, розкладом, умовою `if` та двома залежними jobs. Тепер після кожного push тести запускаються автоматично, і помилку в коді видно одразу за червоним статусом запуску, як це було з функцією `count_vowels` у першій роботі.
