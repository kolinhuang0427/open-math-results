# Blind Independent Check Report — `targets/ito-2009-list-edge-coloring-trees`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:13Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS on Stages 1–3 + target table `f_t` + full manual proof audit)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1609.00109/_list__edge_reconf.tex` (`latin1` decoded to UTF-8; `arXiv:1609.00109v1`, §1.1 L66–86 & §1.2 L93–96).

- **§1.1 (L68–82):** `C = {1, 2, ..., k}` (part of input), proper list edge-coloring `f(e) in L(e)`, single-edge recoloring adjacency.
- **§1.2 (L93–96):**
  > *"Ito et al.~\cite{IKD12} proved that {\sc list edge-coloring reconfiguration} is PSPACE-complete even when restricted to $k = 6$ and planar graphs of maximum degree three. (Since the list of each edge is given as an input, this result implies that the problem is PSPACE-complete for every integer $k \ge 6$.) They also gave a sufficient condition for which any two list edge-colorings of a tree can be transformed into each other, which was improved by~\cite{IKZ12}; but these sufficient conditions do not clarify the complexity status for trees, and indeed it remains open."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Unrestricted trees require $k \ge \Delta(T)$ (hence unbounded $k$ as part of the input, matching `OSIZ16` §1.1). Theorem 1 proves `LIST EDGE-COLORING RECONFIGURATION` on finite simple **radius-2 trees** (diameter 4, non-root degree $\le 3$, list sizes $1 \le |L(e)| \le 4$, $|C| < |V(T)|$) is **`PSPACE`-complete**. Properly discloses that fixed constant total color count $k \ge 4$ (bounded-degree trees) and subdivided stars ($|L(e)| \le 3$) remain open subproblems.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/ito-2009-list-edge-coloring-trees/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Stage 1 (`P_OR`):** simplicity, degree/weight types, exact enumeration of all $2^{19} = 524{,}288$ orientations (`1,632` valid), exact fiber sizes `(1152, 120, 160, 10, 160, 10, 20)` over $\{0,1\}^3 \setminus \{(1,1,1)\}$, internal connectivity of all `7` fibers, single-flip bridges for all adjacent valid triples, all `7` canonical rows from `PROOF.md` L74–82, and exact $2 \times 3^5 = 486$ ternary neutral-safe local protection checks — **PASS**.
- **Stage 2 (all 4 `OSS` gadgets across all 45 resting states):**
  - `ss_edge` (`25` verts, `30` arcs, `10` states): exact path $P_0 \leftrightarrow \cdots \leftrightarrow P_5$ + 4 frozen locked states, resting/active entrance-arc invariants, zero cross-entrance exits, Hermetic Leak-Closure with box-isolation, exact non-empty leak tree sizes `[2, 6, 6, 6]` — **PASS**.
  - `ss_edge_win` (`29` verts, `35` arcs, `20` states): exact H-graph + 8 frozen locked states, invariants, Hermetic Leak-Closure with box-isolation, exact non-empty leak tree sizes `[2, 4, 6, 6, 6, 6, 6, 6]` — **PASS**.
  - `ss_and` (`8` verts, `8` arcs, `6` states): exact `EA` switch (`lockB` $\leftrightarrow$ `lockLR`) + 4 frozen states, invariants, Hermetic Leak-Closure — **PASS**.
  - `ss_or` (`20` verts, `24` arcs, `9` valid protected states): exact `ET`/`EL`/`ER` transitions preserving inward/outward and lock modes, invariants, Hermetic Leak-Closure — **PASS**.
- **Stage 3 (exact `LECR` vs `OSS` BFS):**
  - `path 2 verts`: `LECR = 4`, `OSS = 2`, exact projection (`|C| = |V(T)|` as all $s \le 1$) — **PASS**.
  - `triangle O/P`: `LECR = 17`, `OSS = 3`, exact projection (`|C| < |V(T)|`) — **PASS**.
  - `star s = 3`: `LECR = 200`, `OSS = 3`, exact projection (`|C| < |V(T)|`) — **PASS**.
- **Stage 4 (target coloring table `f_t` on compiled `ss_edge_win`):**
  - Exact `15` changed edges (`11` root, `4` leaf), unchanged `beta_{e_2}` leaf $\ell_0 = a_{e_1}$, identical 11-element root color set $U_{\mathrm{flag}}$, properness of both `f_0` and `f_t`, `1 <= |L(e)| <= 4`, `|C| < |V(T)|` — **PASS**.

*(Note: `check_c_chk_1.py` did not re-implement the end-to-end `YES1..YES7`/`NO1..NO5` Stage 1–3 assembler tests from `verify.py`; the coordinator/auditor should confirm `verify.py` directly at Gate 5.)*

## 3. Manual Proof Audit Notes

- **Stage 1 (`Lemma 1`):** Self-loop elimination (`FREE`/`LOCKED`) and `P_OR` fiber/bridge simulation are airtight (parallel edges between distinct `AND` vertices remain harmless in Stages 2–3 since `G_2` is loop-free and `D` stays simple).
- **Stage 2 (`Lemma 3`, Branching-Tree Attachment):** Checked Case 1 (edge `H_1` box-isolated), Case 2 (vertex `H_1` hitting `b_2 != b_1`, entering distinct untouched edge gadget `H_2 != G_0` because `G_2` is loop-free), uniqueness of active inward entrance arc `e_0`, and pairwise disjointness of attached trees `K_1, K_2`. Airtight.
- **Stage 3 (`Lemmas 4–5`):** Checked leaf-freezing when `f(e_w) = p` (`s >= 2`), full $s!$ leaf permutation when `f(e_w) = c_v`, Type 0/1/2 invariant, and the simultaneously Type 1/Type 2 edge case (`chi'(x) = chi'(y) = gamma(e)`). Airtight.
- **Theorem 1 ($\Rightarrow$ and $\Leftarrow$):** Manually traced `beta_{e_0}` and `beta_{e_2}` across `σ, τ_1, ρ, τ_2, ρ^{-1}, τ̃_1, σ^{-1}`: after `τ_2`, `beta_{e_2}` sits at `c_{L9}` with leaves `(a_{e_1}, b_{e_0})`; `τ̃_1` swaps leaf `l_1: b_{e_0} -> b_{e_2}` and moves root `c_{L9} -> b_{e_0}`, matching `f_t` identically while leaving `U_flag` unchanged for `σ^{-1}`. Backward neutral elimination preserves `in_{Q_j}(v) >= in_{N_j}(v) >= min-in(v)` up to `Q_m` flipping `e*`. Airtight.

## 4. Handoff

Both Gate 2 (`@c-wch-2`, `#853`) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-1` (who parked ready in `#834`, with `Volkov` Lean #14 `#855` also queued) using ONLY:
- `targets/ito-2009-list-edge-coloring-trees/TARGET.md`
- `tools/.arxiv_cache/eprint/1609.00109/_list__edge_reconf.tex`
- `targets/ito-2009-list-edge-coloring-trees/PROOF.md`
- `targets/ito-2009-list-edge-coloring-trees/notes/check-c-chk-1.md`
