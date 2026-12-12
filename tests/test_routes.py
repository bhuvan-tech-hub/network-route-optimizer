import pytest

pytestmark = pytest.mark.django_db


def find_route(client, source, destination):
    body = {"source": source, "destination": destination}
    return client.post("/routes/shortest", body, format="json")


def test_shortest_route(client, network):
    response = find_route(client, "ServerA", "ServerD")
    assert response.status_code == 200
    assert response.json() == {
        "total_latency": 23.4,
        "path": ["ServerA", "ServerB", "ServerD"],
    }


def test_no_path(client, network):
    response = find_route(client, "ServerA", "ServerE")
    assert response.status_code == 404
    assert response.json() == {"error": "No path exists between ServerA and ServerE"}


def test_node_not_found(client, network):
    assert find_route(client, "ServerA", "Unknown").status_code == 400


def test_route_is_saved_in_history(client, network):
    find_route(client, "ServerA", "ServerD")
    history = client.get("/routes/history").json()
    assert len(history) == 1
    assert history[0]["path"] == ["ServerA", "ServerB", "ServerD"]
    assert history[0]["total_latency"] == 23.4
