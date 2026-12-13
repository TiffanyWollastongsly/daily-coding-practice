"""Day 13: graph traversal with breadth-first search (BFS).

The graph is an adjacency dict: node -> list of neighbours.
BFS visits nodes level by level using a queue, so the first time
it reaches a node is along a shortest (fewest-edges) path.
"""

from collections import deque


def bfs(graph, start):
    """Return nodes reachable from start, in BFS visit order."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph, start, goal):
    """Return a shortest path from start to goal, or None if unreachable."""
    if start == goal:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour not in parent:
                parent[neighbour] = node
                if neighbour == goal:
                    path = [goal]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return list(reversed(path))
                queue.append(neighbour)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # isolated node
    }

    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "G") == ["G"]
    assert bfs({}, "X") == ["X"]

    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None

    print("BFS from A:", bfs(graph, "A"))
    print("Shortest A -> F:", shortest_path(graph, "A", "F"))
    print("All tests passed")
