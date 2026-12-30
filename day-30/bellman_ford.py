"""Day 30: Bellman-Ford shortest path (贝尔曼-福特最短路径)."""


def bellman_ford(graph, start):
    """Shortest distances from start, allowing negative edge weights.

    graph maps a node to a list of (neighbour, weight) pairs. Unlike
    Dijkstra (Day 29), weights may be negative -- think of a route
    where some legs earn a rebate -- as long as no negative cycle is
    reachable from start.

    Idea: a shortest path without cycles uses at most V-1 edges, so
    relax every edge V-1 times. After round k, every shortest path
    using at most k edges is already correct, because its last edge
    was relaxed from a distance that was correct after round k-1.
    One extra round that still improves a distance proves a reachable
    negative cycle, and ValueError is raised. Unreachable nodes are
    absent from the result.
    """
    nodes = set(graph)
    for neighbours in graph.values():
        nodes.update(neighbour for neighbour, _ in neighbours)
    distances = {start: 0}
    for _ in range(len(nodes) - 1):
        changed = False
        for node, neighbours in graph.items():
            if node not in distances:
                continue
            for neighbour, weight in neighbours:
                new_dist = distances[node] + weight
                if neighbour not in distances or new_dist < distances[neighbour]:
                    distances[neighbour] = new_dist
                    changed = True
        if not changed:
            break
    for node, neighbours in graph.items():
        if node not in distances:
            continue
        for neighbour, weight in neighbours:
            if distances[node] + weight < distances.get(neighbour, float("inf")):
                raise ValueError("negative cycle reachable from start")
    return distances


if __name__ == "__main__":
    # The rebate edge b->c (-2) makes a->b->c cost 2, beating a->c (4).
    # Dijkstra could settle c at 4 before ever seeing the rebate.
    graph = {
        "a": [("b", 4), ("c", 4)],
        "b": [("c", -2), ("d", 5)],
        "c": [("d", 1)],
        "d": [],
        "isolated": [],
    }
    assert bellman_ford(graph, "a") == {"a": 0, "b": 4, "c": 2, "d": 3}
    assert bellman_ford(graph, "d") == {"d": 0}
    assert "isolated" not in bellman_ford(graph, "a")
    # A negative cycle reachable from the start has no shortest path.
    cyclic = {"x": [("y", 1)], "y": [("x", -3)]}
    try:
        bellman_ford(cyclic, "x")
        raise AssertionError("expected ValueError for negative cycle")
    except ValueError:
        pass
    # The same cycle, unreachable from the start, is harmless.
    assert bellman_ford({"s": [], **cyclic}, "s") == {"s": 0}
    print("All tests passed.")
    print(bellman_ford(graph, "a"))
