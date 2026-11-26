# Kruskal All MST

Finds **every** minimum spanning tree (MST) of an undirected weighted graph.

Kruskal's algorithm usually returns one MST. When several edges share the same weight, there can be more than one MST with the same minimum total weight. This script enumerates all of them using backtracking with union-find (DSU) for cycle checks.

## Requirements

- Python 3.7+
- No external libraries

## Usage

Pass a graph file as an argument:

```
python kruskal_all_mst.py graph.txt
```

Or run it with no argument and type the graph into the terminal. Finish with an empty line (or Ctrl+Z then Enter on Windows, Ctrl+D on Linux/macOS).

```
python kruskal_all_mst.py
```

The minimum weight is computed from the graph, so you don't need to enter it.

## Input format

The first value is the number of nodes `n`. Then come `n` rows of `n` values each, separated by spaces. Row `i`, column `j` is the weight of the edge between node `i` and node `j`. Use `INF` for no edge. The matrix should be symmetric, and the diagonal is ignored.

Example (4 nodes, a square with one diagonal):

```
4
0 1 INF 4
1 0 2 INF
INF 2 0 3
4 INF 3 0
```

## Output

```
Minimum spanning tree weight: 6
Total MSTs with weight 6: 1

MST 1: [(0, 1, 1), (1, 2, 2), (2, 3, 3)]
```

Each edge is written as `(u, v, weight)` using zero-based node indices. If the graph is disconnected, the script reports that no spanning tree exists.

## Notes

- Edges with weight `0` are ignored when building the edge list.
- The search is exponential in the worst case, so it's practical only for small or moderately sized graphs.