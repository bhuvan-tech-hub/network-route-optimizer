# Network Route Optimization API

A Django REST API to store servers (nodes) and network links (edges) with latency,
find the fastest route between two servers, and see the history of route searches.

**Tech:** Python, Django, Django REST Framework, MySQL / SQLite, pytest, GitHub Actions

## How to run

**Run locally (uses SQLite, no setup)**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API runs on http://localhost:8000

**Run tests**

```bash
pytest
```

## APIs

| Method | URL | What it does |
|---|---|---|
| POST | `/nodes` | Add a node `{"name": "ServerA"}` |
| POST | `/edges` | Add an edge `{"source": "ServerA", "destination": "ServerB", "latency": 12.5}` |
| POST | `/routes/shortest` | Find the fastest route `{"source": "ServerA", "destination": "ServerD"}` |
| GET | `/routes/history` | Past searches. Filters: `source`, `destination`, `limit`, `date_from`, `date_to` |
| GET | `/nodes`, `/edges` | List nodes / edges |
| DELETE | `/nodes/{id}`, `/edges/{id}` | Delete a node (its edges are deleted too) / an edge |

Example:

```bash
curl -X POST localhost:8000/routes/shortest -H "Content-Type: application/json" \
     -d '{"source": "ServerA", "destination": "ServerD"}'

{"total_latency": 23.4, "path": ["ServerA", "ServerB", "ServerD"]}
```

## Sample run

Using the example network from the exercise:

```
ServerA --12.5--> ServerB --10.9--> ServerD
   |                                   ^
   +----30----> ServerC -----5---------+
```

| Request | Response |
|---|---|
| `POST /routes/shortest` `{"source":"ServerA","destination":"ServerD"}` | `200` `{"total_latency": 23.4, "path": ["ServerA","ServerB","ServerD"]}` |
| `POST /routes/shortest` `{"source":"ServerD","destination":"ServerA"}` | `404` `{"error": "No path exists between ServerD and ServerA"}` |
| `POST /nodes` `{"name":"ServerA"}` (again) | `400` duplicate name |
| `POST /edges` with `"latency": 0` | `400` latency must be greater than 0 |
| `GET /routes/history?source=ServerA&limit=5` | `200` list of past searches, newest first |

Tests: `pytest -v` gives 17 passed (also run automatically by GitHub Actions on every push).

## Design decisions

- **Algorithm: Dijkstra** (`routing/dijkstra.py`). Latency is always greater than 0, which is
  what Dijkstra needs. BFS was not used because it counts hops and ignores latency.
- **Code structure:** `views.py` handles HTTP, `serializers.py` validates input,
  `services.py` has the route logic, `dijkstra.py` is plain Python with no database.
- **History** stores node names as text, so old history stays even if a node is deleted.
- **Tests were written first** (see the git history), and GitHub Actions runs them on every push.

## Assumptions

- Edges are **one-way**: `A -> B` does not mean `B -> A`. Add both edges for a two-way link.
- Only successful route searches are saved in history.
- History is returned newest first.
