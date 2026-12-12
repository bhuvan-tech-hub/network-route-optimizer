import pytest
from rest_framework.test import APIClient


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def network(client):
    """The example from the exercise: A -> B -> D (23.4) is faster than A -> C -> D (35)."""
    for name in ["ServerA", "ServerB", "ServerC", "ServerD", "ServerE"]:
        client.post("/nodes", {"name": name}, format="json")
    for source, destination, latency in [
        ("ServerA", "ServerB", 12.5),
        ("ServerB", "ServerD", 10.9),
        ("ServerA", "ServerC", 30),
        ("ServerC", "ServerD", 5),
    ]:
        edge = {"source": source, "destination": destination, "latency": latency}
        client.post("/edges", edge, format="json")
