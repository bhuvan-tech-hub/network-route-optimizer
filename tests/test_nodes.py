import pytest

pytestmark = pytest.mark.django_db


def test_create_node(client):
    response = client.post("/nodes", {"name": "ServerA"}, format="json")
    assert response.status_code == 201
    assert response.json()["name"] == "ServerA"


def test_name_missing(client):
    response = client.post("/nodes", {}, format="json")
    assert response.status_code == 400


def test_duplicate_name(client):
    client.post("/nodes", {"name": "ServerA"}, format="json")
    response = client.post("/nodes", {"name": "ServerA"}, format="json")
    assert response.status_code == 400
