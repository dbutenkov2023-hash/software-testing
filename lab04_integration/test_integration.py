import json
import sqlite3

import pytest

from app import create_app, export_tasks, init_db, read_export

pytestmark = pytest.mark.integration


@pytest.fixture
def resources(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    app = create_app(db_path, export_path)
    return app.test_client(), db_path, export_path


def titles_in_db(db_path):
    with sqlite3.connect(db_path) as connection:
        rows = connection.execute("SELECT title FROM tasks ORDER BY id").fetchall()
    return [title for (title,) in rows]


# ---------- HTTP + SQLite + JSON ----------

def test_create_task(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"title": "Написати звіт"})

    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Написати звіт"}
    assert titles_in_db(db_path) == ["Написати звіт"]
    assert read_export(export_path) == [{"id": 1, "title": "Написати звіт"}]


def test_get_tasks(resources):
    client, _, _ = resources
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == ["Перше завдання", "Друге завдання"]


def test_two_tasks_order_in_database(resources):
    client, db_path, _ = resources
    first = client.post("/tasks", json={"title": "Підготувати презентацію"}).get_json()
    second = client.post("/tasks", json={"title": "Захистити лабораторну"}).get_json()

    assert first["id"] < second["id"]
    assert titles_in_db(db_path) == ["Підготувати презентацію", "Захистити лабораторну"]


@pytest.mark.parametrize("body", [{}, {"title": ""}, {"title": "   "}, {"name": "без title"}])
def test_create_task_requires_title(resources, body):
    client, db_path, export_path = resources

    response = client.post("/tasks", json=body)

    assert response.status_code == 400
    assert "title" in response.get_json()["error"]
    assert titles_in_db(db_path) == []
    assert not export_path.exists()


def test_post_without_json_body(resources):
    client, _, _ = resources
    response = client.post("/tasks", data="title=test", content_type="text/plain")
    assert response.status_code == 400


def test_delete_task(resources):
    client, db_path, export_path = resources
    client.post("/tasks", json={"title": "Тимчасове завдання"})
    client.post("/tasks", json={"title": "Залишається"})

    response = client.delete("/tasks/1")

    assert response.status_code == 204
    assert titles_in_db(db_path) == ["Залишається"]
    assert read_export(export_path) == [{"id": 2, "title": "Залишається"}]


def test_delete_missing_task(resources):
    client, _, _ = resources
    response = client.delete("/tasks/42")
    assert response.status_code == 404


# ---------- файлова система ----------

def test_export_empty_list(tmp_path):
    db_path = tmp_path / "empty.db"
    export_path = tmp_path / "empty.json"
    init_db(db_path)

    export_tasks(db_path, export_path)

    assert json.loads(export_path.read_text(encoding="utf-8")) == []


def test_read_export_missing_file(tmp_path):
    assert read_export(tmp_path / "nothing.json") == []


def test_read_corrupted_json(tmp_path):
    broken = tmp_path / "tasks.json"
    broken.write_text('{"id": 1, "title": ', encoding="utf-8")

    with pytest.raises(ValueError, match="пошкоджений"):
        read_export(broken)


def test_new_task_overwrites_corrupted_export(resources):
    client, _, export_path = resources
    export_path.write_text("це не JSON", encoding="utf-8")

    client.post("/tasks", json={"title": "Нове завдання"})

    assert read_export(export_path) == [{"id": 1, "title": "Нове завдання"}]
