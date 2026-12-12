import pytest

pytestmark = pytest.mark.django_db


@pytest.fixture
def two_nodes(client):
    client.post("/nodes", {"name": "ServerA"}, format="json")
    client.post("/nodes", {"name": "ServerB"}, format="json")


def add_edge(client, source="ServerA", destination="ServerB", latency=12.5):
    edge = {"source": source, "destination": destination, "latency": latency}
    return client.post("/edges", edge, format="json")


def test_create_edge(client, two_nodes):
    response = add_edge(client)
    assert response.status_code == 201
    assert response.json()["source"] == "ServerA"
    assert response.json()["destination"] == "ServerB"
    assert response.json()["latency"] == 12.5


def test_latency_must_be_positive(client, two_nodes):
    assert add_edge(client, latency=0).status_code == 400
    assert add_edge(client, latency=-5).status_code == 400


def test_node_not_found(client, two_nodes):
    assert add_edge(client, destination="Unknown").status_code == 400


def test_duplicate_edge(client, two_nodes):
    add_edge(client)
    assert add_edge(client).status_code == 400
