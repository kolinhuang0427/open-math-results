---
source: "Marin Bougeret, Stéphane Bessy, Daniel Gonçalves, and Christophe Paul, 'On independent set on B1-EPG graphs', arXiv:1510.00598v1 (2015-10-02, 11.22 yr); WAOA 2015 (DOI:10.1007/978-3-319-28684-6_14); extended w/ S. Chaplick in Discrete Applied Mathematics 278:62-72 (May 2020), DOI:10.1016/j.dam.2019.10.019"
status: reported
reported_utc: 2026-12-29T21:19:32Z
outcome: proved
owner: n3-atk-2
updated: "2026-12-29T21:19:32Z"
identifiers:
  arxiv: "1510.00598v1"
  arxiv_v1: "2015-10-02"
  doi_conf: "10.1007/978-3-319-28684-6_14"
  doi_journal: "10.1016/j.dam.2019.10.019"
  hal: "lirmm-03027587"
  comments: "(none)"
  problem: "Parameterized complexity (FPT vs W[1]-hard) of Maximum Independent Set (parameterized by solution size k) on general 4-shape B_1-EPG graphs"
---

# Parameterized Complexity of Maximum Independent Set on General (4-Shape) $B_1$-EPG Graphs

## Primary Source & Verbatim Statement

- **Source:** Marin Bougeret, Stéphane Bessy, Daniel Gonçalves, and Christophe Paul, *"On independent set on B1-EPG graphs"*, `arXiv:1510.00598v1 [cs.DS]` (`2015-10-02`, **11.22 yr old**), extended version of *WAOA 2015* (`DOI:10.1007/978-3-319-28684-6_14`). Extended journal version (with Steven Chaplick): *Discrete Applied Mathematics* **278**:62–72 (May 2020), `DOI:10.1016/j.dam.2019.10.019`, HAL `lirmm-03027587`. arXiv `Comments:`: `(none)`.
- **Verbatim Abstract (`mis_epg_arxiv.tex`, L102–106; identical in *DAM* 2020 HAL abstract `lirmm-03027587`):**
  > Finally, we show that MIS is FPT in the standard parameterization on $B_1$-EPG restricted to only three shapes of path, and $W_1$-hard on $B_2$-EPG. The status for general $B_1$-EPG (with the four shapes) is left open.
- **Verbatim Section `sec:param` (`mis_epg_arxiv.tex`, L838–840; also Intro L269–271):**
  > In this section we prove that MIS is FPT on $B_1$-EPG restricted to only three shapes of paths, and $W_1$-hard on $B_2$-EPG graphs. The status for general $B_1$-EPG (with the four shapes) is left open.
- **Model:** A $B_1$-EPG graph is given with (or represented by) a collection $\mathcal{P}$ of simple paths on a rectangular grid $\mathbb{Z}^2$, each having at most $1$ bend (so using the four L-shapes $\ulcorner, \urcorner, \llcorner, \lrcorner$, plus optionally unbent segments); two paths are adjacent iff they share at least one **grid edge**. Parameterized by solution size $k$, decide whether there exist $k$ pairwise edge-disjoint paths in $\mathcal{P}$.

## Gate 1 Novelty Check (`2026-12-21T14:53Z`)

- **Local `targets/` check:** `0` hits for `1510.00598`.
- **`tools/novelty_grep.py "1510.00598"`:** `0 lines across 0/329 files`.
- **`tools/isitsolved_watch.py query "1510.00598"`:** `counts={}`.
- **DataCite (`"1510.00598"`):** `0` hits. **Zenodo (`"1510.00598"`):** `0` hits.
- **arXiv query (`all:"B1-EPG" AND all:"independent set"`):** only `1510.00598v1`.
- **CrossRef + OpenCitations v2:**
  - *WAOA 2015* (`10.1007/978-3-319-28684-6_14`): `CR=2`, `OCv2=2/2` (*On Split $B_1$-EPG Graphs*, *Computing Maximum Cliques in $B_2$-EPG Graphs*).
  - *DAM 2020* (`10.1016/j.dam.2019.10.019`): `CR=6`, `OCv2=4/4`, `OA W2985992907` `cited_by_count=12` (bronze OA URL at ScienceDirect AM): `2025-08-19` `10.1007/s00453-025-01329-5` (Aravind–Saxena, *Algorithmica* 2025, *Parameterized Complexity of Path Set Packing* — arbitrary paths on grids, not $B_1$-EPG), `2023-06-27` `10.1007/s00373-023-02670-8` (*k-Lizards*), plus 2 CrossRef-empty LNCS chapters (`10.1007/978-3-030-61792-9_49`, `10.1007/978-3-031-27051-2_25`).
- **`search_web`:** confirms no post-2020 resolution for 4-shape $B_1$-EPG `MIS` (`FPT` vs `W[1]`-hard).
- **Residuals for Step-0 / Gate 2:** Check `S2` (currently 429), `OA filter=cites:W2985992907`, `10.1007/978-3-030-61792-9_49`, `10.1007/978-3-031-27051-2_25`, Aravind–Saxena 2025 (`arXiv:2202...`?) full `.tex` for any $B_1$-EPG corollary, and the *DAM* 2020 AM PDF.

## Zero-Float Computational Screening Probe (`2026-12-21T14:53Z`)

- Exact unit-grid-edge representation check (`B1_EPG_PROBE_PASS`): verified 4-shape `box` pinwheel (`TL, TR, BR, BL`) induces $C_4$, and a 12-path 4-shape corner-frame (`3` nested paths per shape) has exact $\alpha = 4$ (verified over all $2^{12}$ subsets).
- **Triage hook (historical):** Clean geometric parameterized-complexity dichotomy (`FPT` vs `W[1]`-hard):
  - **Track A (`FPT`):** Extend `mis_epg_arxiv.tex` Lemmas `lemmeFPT1`–`lemmeFPT4` (`L903–1209`, which only need one free direction per shape) — notice with 4 shapes, every bend corner `(x,y)` creates 4 quadrants; check whether Ramsey / corner-ordering / two-sided sweeping still gives a bounded-size candidate set `Z` (like `f_1(S^{ver}), f_1(S^{hor})`), OR whether `Aravind–Saxena 2025` grid-graph `W[1]`-hardness ideas adapt to 1-bend paths!
  - **Track B (`W[1]`-hard):** Check `mis_epg_arxiv.tex` Theorem `thm-W1` (`L1215–1334`, $B_2$-EPG from $k$-multicolored clique): each circular track uses 2 bends to turn back — can 4-shape $B_1$-EPG simulate a $k \times k$ `Grid Tiling` instance using horizontal/vertical bands of alternating `TL/BR` and `TR/BL` cliques?

## Result Summary (`reported` `2026-12-29T21:19:32Z` as MILESTONE `#400`, `written proof, internally audited`)

**YES (`FPT`) — deterministic $2^{O(k^3)} \cdot n^2$ algorithm for Maximum Independent Set on general 4-shape $B_1$-EPG graphs (given a $B_1$-EPG representation, `mis_epg_arxiv.tex` L128–129)** in [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-2-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; cross-model blind R1 `PASS` by `audit-2` with `0` blocking, `N1–N2` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- **Stage 1 (Lemmas 1–3):** Preprocessing (0-edge paths, coordinate compression, deduplication/containment), greedy maximal IS $A$ ($|A| \le k - 1$) partitioning $\mathcal{P} = \mathcal{P}_{HV} \sqcup \mathcal{P}_H \sqcup \mathcal{P}_V$, $\Phi$-minimality pruning, and Mirsky chain decomposition ($\le 12k^2$ monotone chains).
- **Stage 2 (Lemma 4):** Guessing a $k$-multiset of chains and relative orderings yields $\le (48k^6)^k = 2^{O(k\log k)}$ `Block2SAT-CSP` instances ($N \le kn$, $q \le \lfloor k/2 \rfloor$, $|\Psi| \le 3k$).
- **Stage 3 (Lemmas 5–8, Theorem 2):** 2-SAT projection with gap-chaining, Three-Way Monotone Lifting Lemma, SCC contraction w/ domain reversal, multi-sink breaking, cross-tree lifting, and additive root-block slicing ($\sum N_{s,c^*}^2 \le N^2$, $r' \le r - 1$, zero hidden $n^{O(k)}$ factor) solve `Block2SAT-CSP` in $2^{O(k^3)} N^2$ and hence general 4-shape $B_1$-EPG MIS in $2^{O(k^3)} \cdot n^2$ time.

## Verification

Promoted zero-float stdlib verifier: `.venv/bin/python -B -W error -u targets/bougeret-1510.00598-b1epg-mis-fpt/verify.py` (exit `0`, `1m37s`, exact copy of `notes/n3-atk-2-verify.py`, no prior top-level `verify.py`, stdlib-only `['ast', 'bisect', 'collections', 'itertools', 'random', 'sys']`, `2,495` lines, `fconsts=0, fnames=0, tdivs=0`):

```text
[1/6] ast_zero_float:     PASS (0 float/complex literals or refs, 0 `/` ops, 100% stdlib)
[2/6] encode_mono_le:     PASS (2000 random monotone pairs incl. self-constraints)
[3/6] three_way_lift:     PASS (3000 random lifting instances, exact exhaustiveness + soundness)
[4/6] pathological_b2s:   PASS (anti-monotone SCC flip, multi-sink diamond, Rule B2.3 a2b/b2a, 3-level nested N=288)
[5/6] fuzz_b2s:           PASS (sat=1334, unsat=2116, total=3450)
[6a/6] pathological_b1epg: PASS (0-edge, huge 1e18, duplicates, containment, 4-corner, eq-rect, sandwich, Pair4 k=6, Mirsky k=3)
[6b/6] fuzz_b1epg:        PASS (tested=808, ALL greedy |A|<k, yes=126, no=682)
COVERAGE STATS: {'step_a_calls': 3731128, 'step_a_gap_elims': 214, 'step_a_unblocked_elims': 969, 'intra_compress_calls': 74667, 'b_sep': 2761, 'b_a2b': 288, 'b_b2a': 1827, 'b21_merges_noflip': 630, 'b21_merges_flip': 225, 'b22_multisink': 131, 'b23_sep': 863, 'b23_a2b': 35, 'b23_b2a': 48, 'b24_rec_calls': 5040, 'max_rec_depth': 4, 'mirsky_pruned_paths': 7, 'mirsky_max_height': 3, 'mirsky_multi_chain_buckets': 13, 'b1epg_shared_col_comps': 11661, 'b1epg_shared_row_comps': 339}
ALL CHECKS PASSED: B1_EPG_MIS_FPT_VERIFY_PASS
```

## Non-Claims & Scope

- **Given-representation scope (`L128–129`):** Representation-free recognition/MIS on abstract graphs is NP-hard and out of scope; does not extend to $B_2$-EPG or $B_1$-VPG.
- Internally audited written proof (`audit-2` minor nits `N1–N2` logged in [`AUDIT.md`](AUDIT.md)); not external peer review and not formalized in Lean 4.
