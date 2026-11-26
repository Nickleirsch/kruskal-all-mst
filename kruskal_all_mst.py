import sys

INF = float('inf')


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        xroot = self.find(x)
        yroot = self.find(y)
        if xroot != yroot:
            self.parent[yroot] = xroot
            return True
        return False


def parse_value(token):
    """Convert a matrix cell to a number. 'INF' (any case) means no edge."""
    token = token.strip()
    if token.upper() == 'INF':
        return INF
    return float(token) if '.' in token else int(token)


def read_graph(lines):
    """
    Input format:
        n
        n rows of n values, separated by spaces. Use INF for no edge.
    Returns the number of nodes and the list of edges (u, v, w) with u < v.
    """
    tokens = []
    for line in lines:
        tokens.extend(line.split())

    if not tokens:
        raise ValueError("Empty input.")

    n = int(tokens[0])
    values = tokens[1:]
    if len(values) != n * n:
        raise ValueError(f"Expected {n * n} matrix values for {n} nodes, got {len(values)}.")

    matrix = [[parse_value(values[i * n + j]) for j in range(n)] for i in range(n)]

    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            w = matrix[i][j]
            if w != INF and w != 0:
                edges.append((i, j, w))
    return n, edges


def mst_weight(V, edges):
    """Kruskal's algorithm: returns the weight of a minimum spanning tree (or None if disconnected)."""
    dsu = DSU(V)
    weight = 0
    count = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            weight += w
            count += 1
    return weight if count == V - 1 else None


def kruskal_all_mst(V, edges, target_weight):
    results = []
    edges = sorted(edges, key=lambda e: e[2])

    def backtrack(index, curr_edges, curr_weight, dsu, edge_count):
        if curr_weight > target_weight or edge_count > V - 1:
            return
        if edge_count == V - 1:
            if curr_weight == target_weight:
                results.append(list(curr_edges))
            return
        if index == len(edges):
            return

        u, v, w = edges[index]

        # Option 1: include this edge if it does not form a cycle
        dsu_copy = DSU(V)
        dsu_copy.parent = dsu.parent.copy()
        if dsu_copy.union(u, v):
            curr_edges.append((u, v, w))
            backtrack(index + 1, curr_edges, curr_weight + w, dsu_copy, edge_count + 1)
            curr_edges.pop()

        # Option 2: exclude this edge
        backtrack(index + 1, curr_edges, curr_weight, dsu, edge_count)

    backtrack(0, [], 0, DSU(V), 0)
    return results


def main():
    # Read from a file given as the first argument, otherwise from standard input.
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding='utf-8') as f:
            lines = f.readlines()
    else:
        print("Enter the number of nodes, then the adjacency matrix (use INF for no edge).")
        print("Finish with an empty line or Ctrl+Z (Windows) / Ctrl+D (Linux/macOS).")
        lines = []
        for line in sys.stdin:
            if not line.strip():
                break
            lines.append(line)

    V, edges = read_graph(lines)

    target = mst_weight(V, edges)
    if target is None:
        print("The graph is disconnected, so no spanning tree exists.")
        return

    all_msts = kruskal_all_mst(V, edges, target)

    print(f"Minimum spanning tree weight: {target}")
    print(f"Total MSTs with weight {target}: {len(all_msts)}\n")
    for idx, mst in enumerate(all_msts):
        print(f"MST {idx + 1}: {mst}")


if __name__ == "__main__":
    main()
