[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Anggit98tkj/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Anggit98tkj/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver

Fast exact MST solver in Python 3.13, standard library only, written for the make.fun bounty `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`.

## How it works

Kruskal's algorithm with an efficient union-find (union by size, path halving, iterative find, no recursion). Edges are parsed straight from the input bytes with one `split` plus `map(int, ...)`, stored as `(weight, u, v)` triples so a plain sort orders by weight, and loops are dropped before sorting since they can never join a spanning tree. The scan stops as soon as `n - 1` tree edges are taken. Exact Python integers are used throughout, so weights up to `2**62 - 1` and totals past `2**63` stay exact.

Edge cases handled: one vertex (answer `0`), no edges, disconnected graphs (answer `-1`, including an isolated vertex with no edge at all), loops, repeated edges between the same vertices, equal weights, and zero weights.

## Input and output

The grader runs one case at a time. `main.py` reads the graph from `/input/<id>.in` and writes the answer to `/output/<id>.out`.

Input format: first line `n m`, then `m` lines `u v w` with vertices numbered `0` to `n - 1` and `0 <= w < 2**62`. Output: one line with the MST total weight, or `-1` when the graph is not connected.

## Run it

```sh
python3.13 main.py
```

With a case mounted at `/input/<id>.in`, the answer lands in `/output/<id>.out`.

## Tests

Verified against all 7 public examples from the kit (7/7 pass, including the 17,600 vertex practice test) and against an independent Prim implementation on 300 random graphs covering loops, multi-edges, equal weights, giant weights near `2**62`, chains, stars, and disconnected graphs (300/300 match). At the hidden test limits (50,000 vertices, 100,000 edges) a case runs in roughly 0.2 to 0.5 seconds of wall time on this machine, inside the 1.05 to 1.28 second caps.

## License

MIT. See [LICENSE](LICENSE).
