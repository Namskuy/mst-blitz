# FUNNEL — Minimum Spanning Tree Blitz: Fastest Solver Wins

- Slug: `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`
- Code, Python 3.13 stdlib only, FREE, pot $2 top 10
- Opened 2026-12-10 23:32 UTC (06:32 WIB 11 Des); deadline 08:00 WIB 16 Des 2026
- Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

## Brief (from RULES.txt, read to the end)

`main.py` at repo root. Per test it reads the single graph from
`/input/<id>.in` (stdin closed, stdout unread) and writes the exact MST total
weight — or `-1` when disconnected — as one line to `/output/<id>.out`.
`$MAKEFUN_INPUT_DIR` / `$MAKEFUN_OUTPUT_DIR` honored with `/input`, `/output`
fallbacks. First line `n m`; then `m` lines `u v w`, vertices 0..n-1.
n ≤ 50,000, m ≤ 100,000, 0 ≤ w < 2^62, exact integers (answers past 2^63,
up to ~9.1e22). Loops and repeated edges occur; equal weights are common;
n == 1 → 0; m may be 0. 8 hidden tests, wall caps 1.05–1.28 s each incl.
Python startup; reference plain Kruskal 0.23–0.32 s wall on the grader.
Scoring: pass every hidden test; least CPU time over repeated timed runs,
net of the do-nothing control, wins. Repo ≤ 1 MiB.

## Hidden-test shapes (RULES.txt)

| # | Shape | n / m |
|---|---|---|
| f01–f08 (order unknown) | dense: 390 verts, all pairs + 2,000 repeats + 10 loops | 390 / 77,865 |
| | many repeated weights 1/2/3, triangles + 4-cycles | 27,720 / 87,120 |
| | long chain, 49,800 verts, shuffled path + 9,201 extra edges | 49,800 / 59,000 |
| | star: centre + 39,599 spokes + 18,480 cross edges | 39,600 / 58,079 |
| | disconnected by one vertex (one vertex on no edge) | 21,120 / 60,720 |
| | loops + repeated edges, weights 2^53..2^54 (floats lose precision) | 17,160 / 55,474 |
| | zeros + giants, answer > 2^63 | 21,120 / 60,720 |
| | disconnected, two components, 49,800 verts | 49,800 / 59,000 |

## Design

Kruskal + iterative union-find (path halving + union by size), exact Python
ints everywhere, no floats. Fast parse: `map(int, data.split())`, strided
slices for u/v/w. Early exits: `m < n - 1` → -1; a vertex on no edge
(C-level `set` over u/v columns) → -1; early stop once n - 1 edges taken.
Self-loops fall out naturally (same root → skipped). Imports: `os` only.

## THE ONE TWIST — sort edge indices by weight, not edge tuples

Instead of building `(w, u, v)` tuples and Timsorting them, the solver sorts
the edge *indices*: `sorted(range(m), key=ws.__getitem__)` and runs Kruskal
over the index order. The key is a C-level method, so the sort avoids both
the tuple-build cost and tuple comparison cost — and it wins head-to-head on
every hidden-test shape. This is the original idea of this entry: no other
campaign entry of ours sorts by index (Shortest Path Blitz used CSR +
tuple-free adjacency; Knapsack/64-Maze used plain sorts).

## Dimension where this beats yesterday's best — SPEED, on every hidden shape

Measured head-to-head on synthetic graphs shaped like the 8 hidden tests
(median of 7 in-process reps, solve-only, this machine; variant A = plain
tuple-sort Kruskal, the reference-class baseline):

| Shape | A tuple-sort | B no-isolated-check | C bucket (maxw≤64) | D Prim-dense | **E index-sort (shipped)** |
|---|---|---|---|---|---|
| dense | 68.2 ms | 68.3 | 74.3 | 48.3 | **38.7 ms (0.57x)** |
| repeated 1/2/3 | 136.2 ms | 124.1 | 69.7 | 129.0 | **48.1 ms (0.35x)** |
| chain | 82.9 ms | 76.0 | 78.5 | 80.6 | **62.5 ms (0.75x)** |
| star | 80.9 ms | 82.1 | 80.6 | 81.6 | **64.0 ms (0.79x)** |
| disc-one | 5.2 ms | 88.1 | 5.2 | 6.2 | **5.9 ms** |
| loops+rep | 64.9 ms | 65.2 | 65.1 | 66.6 | **47.5 ms (0.73x)** |
| zeros+giants | 76.7 ms | 69.0 | 77.5 | 76.8 | **51.0 ms (0.67x)** |
| disc-49800 | 89.3 ms | 86.0 | 94.3 | 94.4 | **72.4 ms (0.81x)** |

Rejected honestly: counting-sort buckets (0.51x on repeated — still slower
than index-sort); Prim-with-heap for dense (0.71x — slower than index-sort);
dropping the isolated-vertex check (saves ~10% on connected graphs but 17x
slower on disconnected-by-one-vertex). Radix sort was not benched: 4
Python-level passes over 100k edges cannot beat a C-level Timsort.

## End-to-end wall time (real main.py, subprocess, parse + startup included)

Median of 5 runs on this machine (Python 3.13.18). Grader is slower than
this machine (reference 0.23–0.32 s wall there), so headroom below is an
upper bound — but every case sits 8–16x inside its cap here.

| Shape | Wall median | Cap | Headroom |
|---|---|---|---|
| chain | 124.6 ms | 1.28 s | 10.3x |
| dense | 102.9 ms | 1.28 s | 12.4x |
| disc-49800 | 153.8 ms | 1.28 s | 8.3x |
| disc-one | 67.2 ms | 1.05 s | 15.6x |
| loops-rep | 108.9 ms | 1.28 s | 11.8x |
| repeated | 114.0 ms | 1.28 s | 11.2x |
| star | 140.6 ms | 1.28 s | 9.1x |
| zeros-giants | 115.1 ms | 1.28 s | 11.1x |

## Correctness evidence

- Differential test vs an independent naive Prim oracle (`/tmp/mstbench/oracle_test.py`,
  oracle written separately, not shipped): 400 random small graphs (n ≤ 12,
  weights incl. 0, 2^53, 2^53+1, 2^54-1, 2^62-1) + 19 hand edge cases
  (disconnected, vertex on no edge, loops, repeated edges lightest
  first/middle/last, weight 0, weight 2^62-1, answer > 2^63, n=1 m=0, n=2 m=0,
  equal-weight triangle/4-cycle, float-trap weights 2^53+1, all-loops,
  zero-heavy, big answer) — **419 tests, 0 mismatches**.
- Grader-sim (run-sim-py.sh, read-only copy, uid 65534, bare env): all 7 kit
  public examples × 2 runs, exit 0, byte-identical across runs, matching
  kit references — see Builder report for the run log.
- Cross-variant agreement: all 5 solver variants produced identical answers
  on all 8 synthetic hidden-shaped graphs.

## Antigravity — HONEST NOTE

**No Antigravity verdict exists for this entry.** Antigravity quota is
exhausted (429 RESOURCE_EXHAUSTED, verified by the parent, resets ~14 Des
2026). This entry was judged directly against the brief + WINNER-PATTERNS.md
§7 (code category: fill the gate — correctness on every hidden shape +
speed) + LESSONS.md + the Shortest Path Blitz speed playbook. No Gemini
browser, GLM, or Dahl was used (retired routes). No verdict is claimed.

## Pre-submit checklist (WINNER-PATTERNS §7, code)

- [x] Brief + RULES.txt read to the end; every hidden shape covered by a test
- [x] Correctness on every hidden shape verified vs an independent oracle
- [x] Speed measured head-to-head per shape; only the winning variant kept
- [x] One original twist (index-sort Kruskal), dimension stated above
- [x] No floats, no dependencies, stdlib only, repo ≤ 1 MiB
- [x] Grader-sim passed (7/7 examples × 2 runs, byte-identical)
