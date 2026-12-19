---
source: ECCC TR02-021 (Andreas Jakoby, Maciej Liśkiewicz, and Rüdiger Reischuk, "Space Efficient Algorithms for Directed Series-Parallel Graphs", March 2002; §9 "Conclusions and Open Problems", p. 27)
status: reported
owner: scout-2b
updated: 2026-12-12T00:40:30Z
identifiers: ["TR02-021", "Jakoby", "Liskiewicz", "Reischuk", "series-parallel", "EREW PRAM", "recognition", "decomposition", "logarithmic time", "linear processors"]
---

# ECCC TR02-021 §9 — Recognizing and Decomposing Directed Series-Parallel Graphs in Logarithmic Time with Linear Processors on an EREW PRAM

## Exact Primary Source Statement (verbatim, `TR02-021`, §9, p. 27; verified from rendered page image `tr02_021_p27-27.png`)
> "The reachability problem in series-parallel graphs has been shown to be solvable by an EREW PRAM in logarithmic time using $n/\log n$ processors [16]. But it is still open whether also recognition and decomposition can be done in logarithmic time with a linear number of processors."

(Here `[16]` is Tamassia & Vitter, *Parallel Transitive Closure and Point Location in Planar Structures*, SIAM J. Comput. 20:708–725, 1991. In `TR02-021` §1, p. 2, graphs are directed two-terminal series-parallel multigraphs with `n = |V|` vertices and `m = |E|` edges; for simple SP graphs, `m <= 2n - 3 = O(n)`.)

## Resolution Summary
- **Result (`PROOF.md`):** **YES** — deterministic **EREW PRAM** algorithm deciding whether a directed graph `G = (V, E)` with `n` vertices and `m` edges is two-terminal series-parallel (Definition 1 of `TR02-021`) and, if so, constructing an explicit binary series-parallel decomposition tree (with exact terminal orientations):
  - **Simple graphs** (and simple SP graphs, `m <= 2n - 3`): **`O(log n)` time, `O(n)` processors, `O(n)` space** on a deterministic EREW PRAM.
  - **General multigraphs** (`n` vertices, `m` edges): **`O(log(n + m))` time, `O(n + m)` processors, `O(n + m)` space** on a deterministic EREW PRAM (hence `O(log n)` time and `O(n + m)` processors whenever `m = n^{O(1)}`, and time-optimal for super-polynomial `m` by the Cook–Dwork–Reischuk 1986 `Omega(log m)` EREW lower bound for checking all `m` edges).
- **Method:** Combines (1) Cole (1988) deterministic EREW `O(log N)`-time, `O(N)`-processor merge sort and EREW batch lookup / batch aggregate / pointer-jumping primitives to eliminate all concurrent reads and concurrent writes, (2) Chong–Han–Lam (J. ACM 2001) deterministic EREW `O(log n)`-time, `O(n + m)`-processor spanning forest, (3) an `O(n)`-space EREW block-sparse-table `±1` RMQ (for batch LCA) and laminar monotonic-stack block-sparse-table RMQ (for subtree `low`/`high`/ear labels), (4) Tarjan–Vishkin (1985) biconnectivity check + Maon–Schieber–Vishkin (1986) / Ramachandran (1992) open ear decomposition, (5) Eppstein (1992) nested-ear decomposition test **with ANSV completely replaced by a single Cole sort (`PREV_SAME_MIN`)** and proven biconditionally correct, and (6) a `Z_2` Euler-tour prefix-XOR edge-orientation check on the constructed binary SP-tree (plus balanced binary `P`-tree expansion for parallel edges).
- **Verifier (`verify.py`):** **PASS** under `.venv/bin/python -B -W error -u` (zero floating-point arithmetic; asserts exclusive reads & exclusive writes at every simulated EREW step; 24 named edge cases incl. `TR02-021` Fig. 10 `G_1, G_2`, 74 exhaustive simple DAGs `n=2..4`, 400 random SP multigraphs with exact Definition 1 tree verification, 1,000 random/perturbed DAGs, 56 adversarial crossing-interval graphs, 1,500 `±1` RMQ queries).

## Gate 1 Novelty Check (2026-12-12T00:15–00:21Z UTC)
- `tools/novelty_grep.py`: 0 hits for `TR02-021`, `Jakoby`, or EREW SP recognition/decomposition (`watch/snapshots/` only had unrelated `salamon-0904.4512-series-parallel-slowdown` and a Merino–Welsh paper).
- `tools/isitsolved_watch.py`: 0 hits for `TR02-021`, `Jakoby`; 0 matching `series-parallel` entries.
- `gh search code "TR02-021"`: only university course webpage citations of `TR02-021` / *J. Algorithms* 60(2):85–114 (2006).
- OpenAlex forward citers: `W1535347174` (JLR 2004/2006, 19 citers — all logspace/graph-minor/counting), `W2054260295` (Eppstein 1992, 213 citers — checked post-2000 pages 1–2, 0 EREW `O(log n)` improvements), `W2104397737` (Bodlaender–de Fluiter 1996, 49 citers — 0 EREW `O(log n)` improvements; best prior EREW remains BF96 `O(log m log* m)` time with `O(m)` ops, and He–Yesha 1987 / Eppstein 1992 `O(log^2 n)` EREW time).
- Google Search: verified `CHL01` (`J. ACM 48(2):297–323, 2001`) has no errata; verified `Cole 1988` (`SIAM J. Comput. 17(4):770–785`) is deterministic EREW `O(log n)` time, `O(n)` processors; verified He (1991), Arikati–Maheshwari (1994), Schoenmakers (1995) do not achieve `O(log n)` time with `O(n)` processors on EREW PRAM.
- Ready for **Gate 2** novelty check and **independent checker / blind Pro audit**.
