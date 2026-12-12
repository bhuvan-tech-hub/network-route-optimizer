from routing.dijkstra import shortest_path


def test_finds_lowest_latency_path():
    edges = [
        ("ServerA", "ServerB", 12.5),
        ("ServerB", "ServerD", 10.9),
        ("ServerA", "ServerC", 30),
        ("ServerC", "ServerD", 5),
    ]
    total, path = shortest_path(edges, "ServerA", "ServerD")
    assert round(total, 2) == 23.4
    assert path == ["ServerA", "ServerB", "ServerD"]


def test_more_hops_can_be_faster():
    # The direct link is slow; three fast links win. (BFS would get this wrong.)
    edges = [("A", "D", 100), ("A", "B", 1), ("B", "C", 1), ("C", "D", 1)]
    assert shortest_path(edges, "A", "D") == (3, ["A", "B", "C", "D"])


def test_returns_none_when_no_path():
    edges = [("A", "B", 1)]
    assert shortest_path(edges, "B", "A") is None  # edges are one-way
