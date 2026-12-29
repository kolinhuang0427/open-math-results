# Gate 1 Independent Verification — `hoffmann-mfcs2017.47-hexagon-conflict-3cycle`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:34Z`
- **Verdict:** **PASS** (0 blocking defects; 2 tiny prose nits + 1 minor script remark)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (44L), `COUNTEREXAMPLE.md` (86L), `verify.py` (429L), `notes/novelty-scout-1.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: scout-1` (plus optional `outcome: disproved`), top-level `source`, `vor_url`, `vor_pdf_url`, `doi`, `license`, `published`, `updated`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:4:owner: scout-1`).
- Dedup clean (`targets/`, `INDEX.md`, `RESULTS.md` have no other `MFCS.2017.47` or hexagon-conflict target).
- Not modified: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Verified against cached VoR PDF `MFCS.2017.47.pdf` (14 pages), checking `page_image` on pp. 1 (`medium`) and 12–13 (`high`), plus `page_text` on pp. 2–10:
  - **p. 1 (47:1):** Title *Two-Planar Graphs Are Quasiplanar*, Michael Hoffmann and Csaba D. Tóth, MFCS 2017, LIPIcs Vol. 83, Article No. 47, pp. 47:1–47:14, `doi:10.4230/LIPIcs.MFCS.2017.47`, footer `© Michael Hoffmann and Csaba D. Tóth; licensed under Creative Commons License CC-BY`.
  - **pp. 47:12–47:13 (PDF pp. 12–13):** Section 3 (*Conclusions*) open problem quoted verbatim in `TARGET.md`.
  - **p. 47:3 (hexagons, properties (i)–(iii)), p. 47:4 (Observation 5, `f(h) ∈ V(h)`), p. 47:7 (conflict digraph `K = (V, A)` verbatim), p. 47:9 (Lemma 20, `|V(A)| >= 2|A| + 2`), p. 47:10 (Corollary 21, Lemma 27):** all citations and page numbers match verbatim.

## 3. Mathematical & Geometric Hand-Audit

- **Coordinates & symmetry:** `T(x, y) = (-y, x - y)` has `det T = 1`, `T^3 = I`, mapping `A -> B -> C -> A` (`0->3->6`, `1->4->7`, `2->5->8`).
- **Simple straight-line 2-plane drawing `D`:** 9 distinct points, strict general position (0 collinear triples of 84), 21 simple edges (12 crossing-free boundary edges + 9 crossing edges in 3 triples of 3), 9 proper crossings at 9 distinct rational points (no triple points), every crossing edge crossed exactly twice.
- **Hexagon topology & disjointness:** Each `∂R(h_i)` is a simple CCW 6-gon (`2 Area = 128`) containing its 3 open crossing segments strictly inside (midpoints have winding number `1`, zero boundary crossings), so all 6 vertices lie on the outer face of each 3-crossing (untangled). All 3 vertices of `V(h_j) \ V(h_i)` lie strictly outside `R(h_i)`, so the 3 regions have pairwise disjoint interiors (**modulo tiny `i`/`j` swap typo** on `COUNTEREXAMPLE.md:50` noted below).
- **Observation 5 & Lemma 20:** pairwise overlaps = `3 <= 5`, triple overlap = `0 <= 2`; `|V(A')| >= 2|A'| + 2` for all nonempty `A' ⊆ H` (`6>=4`, `9>=6`, `9>=8`). Each hexagon subgraph is isomorphic to `K_{3,3}` (`{0,2,4}` vs `{1,3,5}`).
- **Section 3 cycle-forcing proof:** Both cases (`v_1 ∈ A` and `v_1 ∈ B`) rigorously force a directed 2-cycle or 3-cycle in `K` using only `V(h_1)=A∪B, V(h_2)=B∪C, V(h_3)=C∪A` and injectivity of `f`. Exact partition `162 = 108 (2-cycle) + 54 (only 3-cycle: 27 in A×B×C, 27 in B×C×A) + 0 (cycle-free)`.
- **Scope & non-claims:** Correctly restricts disproof to the *"neither 2- nor 3-cycles"* alternative; discloses that `54` assignments avoid 2-cycles, that Theorems 1–2 and Lemmas 23/27 are unaffected (`f=(0,3,6)` gives smooth nonghost `(0,6,3)`), and that `G` is not claimed globally edge-maximal 2-planar (`21 < 5·9-10 = 35`).

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_hoffmann17.py`, zero-float, written before reading `verify.py`, using exact rational crossing points, winding numbers, and full integer polar-angle planarization face tracing):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_hoffmann17.py` — **exit `0`**:
    - `GENERAL_POSITION_OK triples=84`
    - `SIMPLE_2PLANE_DRAWING_OK edges=21 crossings=9 distinct=9`
    - `HEX_INTERIORS_DISJOINT_OK area2=128`
    - `OBS5_LEMMA20_OK`
    - `PLANAR_FACES=23 EMPTY_CENTRAL=3 NON_EMPTY=20 SATURATED_NON_EDGES=15`
    - `CONFLICT_ENUM_OK total=162 has_2=108 only_3=54 clean=0`
    - `CLEAN_ROOM_HOFFMANN17_OK`
- **Finder's `verify.py` (429L):**
  - External AST audit: imports `['ast', 'from:pathlib']`; hits `[(45, 'Mod'), (50, 'Mod'), (132, 'Mod'), (196, 'Mod'), (261, 'Mod'), (266, 'Mod'), (270, 'Mod'), (307, 'Mod')]` (all pure integer `%`). Zero floats/div/floor-div/pow/banned names.
  - Execution: `.venv/bin/python -B -W error -u targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `VERIFY_GEOMETRY=PASS vertices=9 edges=21 collinear=0 crossings=9 distinct_pts=9 areas=[128, 128, 128] non_edges_saturated=15`
    - `VERIFY_CONFLICT_CYCLES=PASS total=162 has_2cycle=108 only_3cycle=54 cycle_free=0`
    - `ALL_CHECKS_PASSED`

## 5. Minor Nits (Non-Blocking)

1. **`COUNTEREXAMPLE.md:50`:** Since `int(R(h_i))` is connected and disjoint from `∂R(h_j)`, either `int(R(h_i)) ⊆ ext(R(h_j))` (disjoint interiors) or `int(R(h_i)) ⊆ int(R(h_j))`, giving `R(h_i) ⊆ R(h_j)` (not `R(h_j) ⊆ R(h_i)` as written); the latter is ruled out by `V(h_i) \ V(h_j)` lying strictly outside `R(h_j)`.
2. **`COUNTEREXAMPLE.md:55`:** States *"across these 20 regions"*; the full planarization has `23` faces (`2 - 18 + 39 = 23`), namely the `20` vertex-incident regions (`T_in`, `T_out`, and `18` outer cells) plus `3` empty central triangles (which touch only crossing edges and are unreachable in the BFS).
3. **Script note:** `verify.py:296-318` hard-codes the adjacency of the `20` vertex-incident regions (`T_in`, `T_out`, `18` outer cells) rather than tracing them from polar angles; our clean-room polar-angle planarization independently confirmed the exact `23`-face embedding and all `15` saturated non-edges.

## 6. Gate 1 Verdict & Handoff

**PASS**. Ready for Gate 2 novelty check (`watch-3`).
