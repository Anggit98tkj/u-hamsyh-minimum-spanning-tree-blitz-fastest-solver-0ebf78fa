import os

def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    in_path = os.path.join(in_dir, name)
    out_path = os.path.join(out_dir, name[:-3] + ".out") if name.endswith(".in") else os.path.join(out_dir, name + ".out")
    with open(in_path, "rb") as f:
        data = f.read().split()
    it = map(int, data)
    n = next(it)
    m = next(it)
    if n == 1:
        with open(out_path, "w") as f:
            f.write("0\n")
        return
    need = n - 1
    # Triples come in file order (u, v, w); store as (w, u, v) so a plain
    # sort orders by weight. Loops (u == v) can never join a spanning
    # tree, so drop them before sorting.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    if len(edges) < need:
        with open(out_path, "w") as f:
            f.write("-1\n")
        return
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        # find(u) with path halving
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    with open(out_path, "w") as f:
        f.write(str(total) if taken == need else "-1")
        f.write("\n")

main()
