"""Day 29: Dijkstra's shortest path (迪杰斯特拉最短路径)."""

import heapq


def dijkstra(graph, start):
    """Shortest distances from start to every reachable node.

    graph maps a node to a list of (neighbour, weight) pairs; weights
    must be non-negative. A min-heap always expands the closest
    not-yet-settled node next: once a node is popped with the smallest
    tentative distance in the heap, no shorter path to it can appear
    later, because every other route goes through a node that is
    already at least as far away. Stale heap entries (a longer distance
    recorded before a shorter one was found) are skipped on pop.
    Unreachable nodes are simply absent from the result.
    """
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue  # stale entry; a shorter path already settled it
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if neighbour not in distances or new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


def shortest_path(graph, start, goal):
    """One shortest path from start to goal as a list, or None.

    Same search as dijkstra(), additionally remembering which node each
    best distance came from, then walking those links back from goal.
    """
    distances = {start: 0}
    previous = {}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue
        if node == goal:
            break
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if neighbour not in distances or new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                previous[neighbour] = node
                heapq.heappush(heap, (new_dist, neighbour))
    if goal not in distances:
        return None
    path = [goal]
    while path[-1] != start:
        path.append(previous[path[-1]])
    return path[::-1]


if __name__ == "__main__":
    # Direct edge a->c costs 10, but a->b->c costs only 3.
    graph = {
        "a": [("b", 1), ("c", 10)],
        "b": [("c", 2), ("d", 5)],
        "c": [("d", 1)],
        "d": [],
        "isolated": [],
    }
    assert dijkstra(graph, "a") == {"a": 0, "b": 1, "c": 3, "d": 4}
    assert dijkstra(graph, "d") == {"d": 0}
    assert "isolated" not in dijkstra(graph, "a")
    assert shortest_path(graph, "a", "d") == ["a", "b", "c", "d"]
    assert shortest_path(graph, "a", "a") == ["a"]
    assert shortest_path(graph, "a", "isolated") is None
    # Zero-weight edges are fine; only negative weights break it.
    assert dijkstra({"x": [("y", 0)], "y": []}, "x") == {"x": 0, "y": 0}
    print("All tests passed.")
    print(dijkstra(graph, "a"), shortest_path(graph, "a", "d"))
