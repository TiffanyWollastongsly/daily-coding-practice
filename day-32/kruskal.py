"""Day 32: Kruskal minimum spanning tree (克鲁斯卡尔最小生成树)."""


def kruskal(nodes, edges):
    """Cheapest set of edges connecting every node, with no cycles.

    edges is a list of (weight, a, b) for an undirected graph. Returns
    (total_weight, chosen_edges) where chosen_edges keeps the input
    (weight, a, b) shape, in the order Kruskal picked them. Raises
    ValueError if the graph is disconnected, since then no spanning
    tree exists.

    Idea: sort edges cheapest first and take each one unless its two
    ends are already connected through chosen edges (taking it would
    close a cycle and only add cost). A union-find tracks which nodes
    are already connected, so each check is nearly O(1). Greedy works
    here because the cheapest edge crossing any cut is always safe.
    """
    parent = {node: node for node in nodes}

    def find(node):
        root = node
        while parent[root] != root:
            root = parent[root]
        while parent[node] != root:  # path compression
            parent[node], node = root, parent[node]
        return root

    chosen = []
    total = 0
    for weight, a, b in sorted(edges):
        root_a, root_b = find(a), find(b)
        if root_a == root_b:
            continue  # already connected: this edge would form a cycle
        parent[root_a] = root_b
        chosen.append((weight, a, b))
        total += weight
        if len(chosen) == len(parent) - 1:
            break
    if len(chosen) != len(parent) - 1:
        raise ValueError("graph is disconnected: no spanning tree")
    return total, chosen


if __name__ == "__main__":
    # Cheapest first: b-c(1), a-b(2) connect a, b, c; a-c(3) would
    # close a cycle and is skipped; c-d(4) finishes the tree.
    edges = [(2, "a", "b"), (3, "a", "c"), (1, "b", "c"),
             (4, "c", "d"), (5, "b", "d")]
    total, chosen = kruskal(["a", "b", "c", "d"], edges)
    assert total == 7
    assert chosen == [(1, "b", "c"), (2, "a", "b"), (4, "c", "d")]

    # A single node needs no edges; equal weights are fine either way.
    assert kruskal(["x"], []) == (0, [])
    total, chosen = kruskal([1, 2, 3], [(1, 1, 2), (1, 2, 3), (1, 1, 3)])
    assert total == 2 and len(chosen) == 2

    # Disconnected: d can never be reached, so there is no tree.
    try:
        kruskal(["a", "b", "d"], [(1, "a", "b")])
    except ValueError:
        pass
    else:
        raise AssertionError("disconnected graph not detected")

    print("All tests passed.")
    total, chosen = kruskal(["a", "b", "c", "d"], edges)
    print(f"total={total}, edges={chosen}")
