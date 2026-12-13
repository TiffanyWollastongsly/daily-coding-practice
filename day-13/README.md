# Day 13: graph traversal

Breadth-first search (BFS) over a graph given as an adjacency dict
(node -> list of neighbours).

- `bfs(graph, start)` returns the reachable nodes in BFS visit order,
  using a queue and a visited set so each node is processed once.
- `shortest_path(graph, start, goal)` records each node's parent during
  BFS and walks back from the goal; because BFS expands level by level,
  the path found uses the fewest edges. It returns `None` when the goal
  is unreachable.

Run it (includes assert self-tests):

```bash
python3 day-13/graph_traversal.py
```
