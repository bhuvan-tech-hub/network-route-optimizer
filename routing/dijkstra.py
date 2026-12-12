import heapq
from collections import defaultdict


def shortest_path(edges, source, destination):
    """Dijkstra's algorithm.

    edges: list of (source, destination, latency) tuples. Edges are one-way.
    Returns (total_latency, path), or None if there is no path.
    """
    graph = defaultdict(list)
    for start, end, latency in edges:
        graph[start].append((end, latency))

    # The heap always gives us the route with the lowest latency so far.
    heap = [(0, source, [source])]
    visited = set()

    while heap:
        total, node, path = heapq.heappop(heap)
        if node == destination:
            return total, path
        if node in visited:
            continue
        visited.add(node)
        for neighbour, latency in graph[node]:
            if neighbour not in visited:
                heapq.heappush(heap, (total + latency, neighbour, path + [neighbour]))

    return None
