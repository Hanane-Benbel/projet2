import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_home(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.get_json()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_add(client):
    r = client.get("/add?a=2&b=3")
    assert r.status_code == 200
    assert r.get_json()["result"] == 5


def test_add_invalid(client):
    r = client.get("/add?a=abc&b=3")
    assert r.status_code == 400
