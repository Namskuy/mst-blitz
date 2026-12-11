# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Namskuy/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Namskuy/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver in Python 3.13 (stdlib only) for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa):
read one graph from `/input/<id>.in`, write the total weight of its minimum
spanning tree — or `-1` when disconnected — to `/output/<id>.out`.

## How it works

Kruskal + iterative union-find (path halving, union by size), exact integers
throughout (weights reach 2^62 − 1, totals pass 2^63 — no floats anywhere).
The twist: edges are ordered by sorting their **indices** by weight
(`sorted(range(m), key=ws.__getitem__)`), which beat tuple-sort Kruskal on
every hidden-test shape in head-to-head benchmarks (dense 0.57x,
repeated-weights 0.35x, chain 0.75x). Two free early exits — `m < n - 1` and
a vertex on no edge — answer disconnected graphs without sorting.

End-to-end wall time on synthetic graphs shaped like the 8 hidden tests:
67–154 ms per case vs 1.05–1.28 s caps. Correctness: 419 differential tests
vs an independent Prim oracle, 0 mismatches; all 7 public examples pass the
grader-sim twice, byte-identical.

See [FUNNEL.md](FUNNEL.md) for the full design, benchmark tables, and
correctness evidence.
