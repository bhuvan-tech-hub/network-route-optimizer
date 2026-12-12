from .dijkstra import shortest_path
from .models import Edge, RouteQuery


def find_shortest_route(source, destination):
    """Find the fastest route and save it in history. Returns None if there is no path."""
    edges = Edge.objects.values_list("source__name", "destination__name", "latency")
    result = shortest_path(edges, source, destination)
    if result is None:
        return None

    total_latency, path = result
    return RouteQuery.objects.create(
        source=source,
        destination=destination,
        total_latency=round(
            total_latency, 2
        ),  # 12.5 + 10.9 = 23.400000000000002 -> 23.4
        path=path,
    )


def get_history(
    source=None, destination=None, date_from=None, date_to=None, limit=None
):
    queries = RouteQuery.objects.order_by("-created_at")  # newest first
    if source:
        queries = queries.filter(source=source)
    if destination:
        queries = queries.filter(destination=destination)
    if date_from:
        queries = queries.filter(created_at__gte=date_from)
    if date_to:
        queries = queries.filter(created_at__lte=date_to)
    if limit:
        queries = queries[:limit]
    return queries
