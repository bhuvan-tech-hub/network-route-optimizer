import pytest

pytestmark = pytest.mark.django_db


@pytest.fixture
def history(client, network):
    for source, destination in [
        ("ServerA", "ServerD"),
        ("ServerB", "ServerD"),
        ("ServerA", "ServerB"),
    ]:
        body = {"source": source, "destination": destination}
        client.post("/routes/shortest", body, format="json")


def test_filter_by_source(client, history):
    rows = client.get("/routes/history", {"source": "ServerA"}).json()
    assert len(rows) == 2
    assert all(row["source"] == "ServerA" for row in rows)


def test_limit(client, history):
    rows = client.get("/routes/history", {"limit": 1}).json()
    assert len(rows) == 1


def test_invalid_limit(client, history):
    assert client.get("/routes/history", {"limit": 0}).status_code == 400
