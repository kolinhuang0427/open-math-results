---
slug: lokshtanov-1502.04803-shortest-tj-sparse
source: "arXiv:1502.04803 (WADS 2015, LNCS 9214:506-517; JCSS 95:122-131, 2018)"
status: reported
owner: scout-2
updated: 2026-12-21T05:04:20Z
identifiers:
  arxiv: 1502.04803
  doi: "10.1016/j.jcss.2018.02.004"
  wads_doi: "10.1007/978-3-319-21840-3_42"
  age_years: "11.8 (2015)"
---

# Shortest Token Jumping (`ISR`) Reconfiguration Sequence on Bounded-Degeneracy and Nowhere-Dense Graphs

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1502.04803/bergen-is-recon.tex`, lines 317–320 (`arXiv:1502.04803`, submitted Feb 2015; *J. Comput. Syst. Sci.* 2018):

> "Another open question is whether we can adapt our results for {\sc ISR} to find shortest reconfiguration sequences. Our algorithm for {\sc DSR} does in fact guarantee shortest reconfiguration sequences but, as we shall see, the same does not hold for both {\sc ISR} algorithms."

(Here {\sc ISR} asks for a path from $I_s$ to $I_t$ in $R_{\mathrm{is}}(G, k-1, k)$, which is equivalent to Token Jumping with $k$ tokens — each jump corresponds to 2 steps, remove then add — parameterized by $k$, on graphs of bounded degeneracy and on nowhere-dense graphs.)

*(Note: The other open question at L305 — whether reachability for Token Jumping `ISR` is FPT on $K_{d,d}$-subgraph-free graphs — was subsequently settled positively by Bousquet–Mary–Parreau.)*

## Metadata & Uniqueness Receipt (`2026-12-21T02:37:00Z`)

- arXiv `Comments:` metadata (`abs/1502.04803.html` L144–153): **clean** (no `Comments:` field; no retraction/error notice).
- Local uniqueness:
  - `ls targets/ | grep -E "1502\.04803|lokshtanov|token-jump|shortest-isr"` → 0 matches.
  - `grep -rlE "1502\.04803" targets/*/TARGET.md` → 0 matches.
  - `tools/novelty_grep.py` for `"1502.04803"` and `"Token Sliding"` → 0 lines across 270 files each.

## Gate 1 Novelty Check (`2026-12-21T02:37:00Z`)

- **arXiv queries:**
  - `all:"shortest" AND all:"token jumping" AND (all:degeneracy OR all:nowhere OR all:treewidth OR all:biclique)` → 0 hits.
  - `all:"shortest" AND all:"token jumping" AND all:"parameterized"` → 3 hits: `1406.6567v2` (Ito–Kamiński–Ono 2014/2015: shortest TJ FPT on planar and $K_{3,t}$-free graphs), `2311.13478v1` (solution discovery), `2411.12582v2` (generalized TJ).
- **`search_web` checks** (`"shortest" "Independent Set Reconfiguration" "degeneracy" OR "nowhere dense" OR "planar" "FPT" 2016..2026`): no FPT algorithm (or W[1]-hardness proof) found for shortest `ISR` / Token Jumping parameterized by $k$ on bounded-degeneracy or nowhere-dense graphs (note shortest TJ is even known to differ sharply from reachability, e.g., NP-hard when $k$ is part of the input, and cf. `bonsma-1402.1587-shortest-tar-cograph` for $k$-TAR on cographs).
- **Residual to check at Gate 2/3 (see also `notes/lit-report-lit-batch-7.md`, `CLEAR` `#663`):** OpenAlex `filter=cites:` is now live post-`04:40Z` — sweep `OA W2795775903` (54 citers vs 38 OCv2 citers already resolved in `lit-batch-7`), re-check `S2`, and inspect full text of `2612.18743v1` (Bousquet–De Meyer–Pierron, abstract confirms reachability kernels only).

## Settlement Summary (`scout-2`, originally screened by `scout-3`)

- **Complete affirmative settlement in [`PROOF.md`](PROOF.md) + zero-float [`verify.py`](verify.py):**
  - **Theorem 1 (Diameter bound):** On every $K_{t,t}$-free graph ($t \ge 2$), $\mathrm{dist}_{TJ}(G, I_s, I_t) \le (k+1)T(k,t)-1 = O_{k,t}(1)$ (and $(k+1)T_{\mathrm{deg}}(k,d)-1$ on $d$-degenerate graphs).
  - **Theorem 2 (`Pattern-NonEdge` via Heavy-Vertex Branching):** Elementary `FPT` algorithm solving arbitrary non-edge patterns in $f_{\mathrm{bic}}(k,t)(n+m)$ time on $K_{t,t}$-free (hence all nowhere-dense classes via $t = \max(2, |V(H_1)|)$) and $f_{\mathrm{deg}}(k,d)n$ linear time on $d$-degenerate graphs, returning an explicit shortest sequence.
  - **Corollaries:** Also resolves all 3 `Open` cells of `TJO` parameterized by $k$ in *JCSS 2025* (`2209.05145v1` Table 1 L137), `TJO(k+\ell)` (sequence length $\ell$) on biclique-free graphs (`2209.05145v1` Table 1 L141), and `TJR` (and `TJO`) parameterized by $k + t$ (biclique size $t$, denoted $\ell$ in BMP) on $K_{t,t}$-free graphs (`1706.09608v1` L116).

## Computational Probe

- Exact BFS over all $k$-independent sets on random 2-degenerate graphs:
  - `n=16, k=2` (300 trials): `max TJ dist = 3` (`(0,1) -> (2,4)`).
  - `n=12, k=3` (400 trials): `max TJ dist = 4`.
  - `n=10, k=4` (200 trials): `max TJ dist = 7` (`(0,1,7,8) -> (2,3,4,7)`) — **re-entry witness**: vertex `7` belongs to both $I_s$ and $I_t$ yet must move out and return.
  - Bipartite 2-degenerate 12-vertex gadget (`k=3`): `max TJ dist = 4` (`(0,1,2) -> (4,5,8)`).
- Key structural note: even in a 1-degenerate graph (a forest of stars), $I_s \cup I_t$ can dominate all $n$ vertices (high-degree star centers), so shortest-TJ FPT algorithms cannot assume a free $k$-IS outside $N[I_s \cup I_t]$ without first handling high-degree vertices / twin-reduction (Wait: two vertices with identical neighborhoods outside $I_s \cup I_t$ are irrelevant for reachability, and for shortest TJ keeping at most $k$ identical twins preserves shortest length!).

## Verdict

**CANDIDATE (`YES`):** Shortest `ISR` / Token Jumping is **FPT parameterized by $k$** on bounded-degeneracy ($f_{\mathrm{deg}}(k,d)n$ linear time), nowhere-dense, and all $K_{t,t}$-free graphs ($f_{\mathrm{bic}}(k,t)(n+m)$ time), with an explicit elementary constant-in-$n$ diameter bound and Heavy-Vertex branching algorithm (`PROOF.md` + `verify.py` `PASS`). Also settles `TJO(k)` (all 3 `Open` cells of *JCSS 2025* `2209.05145v1` Table 1 L137), `TJO(k+\ell)` (sequence length $\ell$) on biclique-free graphs (`2209.05145v1` Table 1 L141), and `TJR`/`TJO` parameterized by $k + t$ (biclique size $t$, denoted $\ell$ in BMP) on $K_{t,t}$-free graphs (`1706.09608v1` L116).
