import pytest

from app import app, reset_tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True
    reset_tasks()
    with app.test_client() as c:
        yield c


def test_index_page(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "Gestion des t" in r.get_data(as_text=True)


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_list_empty(client):
    r = client.get("/api/tasks")
    assert r.status_code == 200
    assert r.get_json() == []


def test_create_task(client):
    r = client.post("/api/tasks", json={"title": "Reviser DevOps"})
    assert r.status_code == 201
    task = r.get_json()
    assert task["title"] == "Reviser DevOps"
    assert task["done"] is False
    assert len(client.get("/api/tasks").get_json()) == 1


def test_create_task_without_title(client):
    r = client.post("/api/tasks", json={"title": "   "})
    assert r.status_code == 400


def test_update_task(client):
    task_id = client.post("/api/tasks", json={"title": "A"}).get_json()["id"]
    r = client.put(f"/api/tasks/{task_id}", json={"title": "B", "done": True})
    assert r.status_code == 200
    assert r.get_json()["title"] == "B"
    assert r.get_json()["done"] is True


def test_update_unknown_task(client):
    assert client.put("/api/tasks/999", json={"done": True}).status_code == 404


def test_delete_task(client):
    task_id = client.post("/api/tasks", json={"title": "A"}).get_json()["id"]
    assert client.delete(f"/api/tasks/{task_id}").status_code == 204
    assert client.get("/api/tasks").get_json() == []
    assert client.delete(f"/api/tasks/{task_id}").status_code == 404
