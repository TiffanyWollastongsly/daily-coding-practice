"""Day 31: Floyd-Warshall all-pairs shortest paths (弗洛伊德全源最短路径)."""


def floyd_warshall(graph):
    """Shortest distance between every pair of nodes.

    graph maps a node to a list of (neighbour, weight) pairs. Weights
    may be negative (like Day 30's Bellman-Ford), but no negative
    cycle may exist, or some distances would be -infinity.

    Returns a dict of dicts: result[a][b] is the shortest a -> b
    distance. Unreachable pairs are absent, and result[a][a] is 0.

    Idea: grow the set of allowed intermediate stops one node at a
    time. When node k joins the set, every path may now route through
    k, so a -> b can improve to a -> k -> b. After every node has
    joined, all paths are allowed and the table is final. That is
    three nested loops, O(V^3) -- worth it when you need every pair
    (Dijkstra/Bellman-Ford answer one start at a time).
    """
    nodes = set(graph)
    for neighbours in graph.values():
        nodes.update(neighbour for neighbour, _ in neighbours)
    dist = {a: {a: 0} for a in nodes}
    for a, neighbours in graph.items():
        for b, weight in neighbours:
            if b not in dist[a] or weight < dist[a][b]:
                dist[a][b] = weight
    for k in nodes:
        for a in nodes:
            if k not in dist[a]:
                continue
            via_k = dist[a][k]
            for b, k_to_b in dist[k].items():
                new = via_k + k_to_b
                if b not in dist[a] or new < dist[a][b]:
                    dist[a][b] = new
    for a in nodes:
        if dist[a][a] < 0:
            raise ValueError("negative cycle reachable from " + repr(a))
    return dist


if __name__ == "__main__":
    # Negative edge c->b (-2): a->c->b costs 1, beating direct a->b (4).
    graph = {
        "a": [("b", 4), ("c", 3)],
        "b": [("d", 2)],
        "c": [("b", -2), ("d", 5)],
        "d": [],
        "e": [],  # isolated: only reaches itself
    }
    result = floyd_warshall(graph)
    assert result["a"] == {"a": 0, "b": 1, "c": 3, "d": 3}
    assert result["c"] == {"c": 0, "b": -2, "d": 0}
    assert result["d"] == {"d": 0}
    assert result["e"] == {"e": 0}
    assert "e" not in result["a"]  # unreachable pairs are absent

    # Parallel edges: keep the cheaper one.
    assert floyd_warshall({"a": [("b", 5), ("b", 2)]})["a"]["b"] == 2

    # A negative cycle (a->b->a costs -1) has no shortest path.
    try:
        floyd_warshall({"a": [("b", 1)], "b": [("a", -2)]})
    except ValueError:
        pass
    else:
        raise AssertionError("negative cycle not detected")

    print("All tests passed.")
    for a in sorted(result):
        row = ", ".join(f"{b}={result[a][b]}" for b in sorted(result[a]))
        print(f"{a}: {row}")
