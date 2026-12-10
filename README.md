[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=h379tqrk)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/karmilanerila/mst-blitz-v1/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=h379tqrk)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/karmilanerila/mst-blitz-v1/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=h379tqrk)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

A fast pure-Python (3.13, standard library only) minimum spanning tree
solver for the [make.fun bounty](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=h379tqrk).

`main.py` reads the single graph file in `/input/<id>.in` and writes the
total weight of a minimum spanning tree (or `-1` when the graph is
disconnected) to `/output/<id>.out`.

Method: Kruskal with C-level input parsing (`bytes.split` + `map(int,
...)`), edges ordered by weight via an index sort with the C timsort
(plain-int comparisons, so tie-heavy inputs cost nothing extra), and an
inlined union-find over a single parent array (negative sizes at roots,
path halving). A C-level set check short-circuits graphs with a vertex
on no edge. All weights are exact Python ints, so answers past 2^63
stay exact; loops, repeated edges, weight 0, `n = 1`, and `m = 0` are
all handled.

Local verification: 7/7 public examples byte-identical (run twice),
and faster than a plain reference Kruskal on every synthetic 2x-scale
shape of the 8 hidden tests (1.13x–2.76x per shape, 1.49x total CPU).

[Enter via make.fun](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=h379tqrk)
