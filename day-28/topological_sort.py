"""Day 28: Topological sort (拓扑排序)."""

from collections import deque


def topological_sort(nodes, edges):
    """Order nodes so every edge u -> v puts u before v.

    Kahn's algorithm: repeatedly take a node with indegree zero,
    remove its outgoing edges, and enqueue any node whose indegree
    drops to zero. Returns None when the graph has a cycle, because
    then some nodes never reach indegree zero.
    """
    indegree = {node: 0 for node in nodes}
    neighbours = {node: [] for node in nodes}
    for u, v in edges:
        neighbours[u].append(v)
        indegree[v] += 1

    ready = deque(node for node in nodes if indegree[node] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for nxt in neighbours[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)

    return order if len(order) == len(nodes) else None


def can_finish(num_courses, prerequisites):
    """True when every course can be taken in some order.

    Each prerequisite pair [course, before] is an edge before -> course,
    so this is just cycle detection on the course graph.
    """
    edges = [(before, course) for course, before in prerequisites]
    return topological_sort(list(range(num_courses)), edges) is not None


if __name__ == "__main__":
    assert topological_sort([], []) == []
    assert topological_sort(["a"], []) == ["a"]
    order = topological_sort(
        ["compile", "link", "test", "package"],
        [("compile", "link"), ("link", "test"), ("test", "package")],
    )
    assert order == ["compile", "link", "test", "package"]
    # Diamond: a before b and c, both before d; b/c order may swap.
    order = topological_sort(
        ["a", "b", "c", "d"],
        [("a", "b"), ("a", "c"), ("b", "d"), ("c", "d")],
    )
    assert order[0] == "a" and order[-1] == "d" and set(order[1:3]) == {"b", "c"}
    assert topological_sort(["a", "b"], [("a", "b"), ("b", "a")]) is None
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    assert can_finish(1, []) is True
    print("All tests passed.")
    print(topological_sort(
        ["compile", "link", "test", "package"],
        [("compile", "link"), ("link", "test"), ("test", "package")],
    ))
