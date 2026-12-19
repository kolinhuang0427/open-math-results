# Independent Check Report — `bn-1412.3493-circular-mixing-q2` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:29Z` (v2 re-check after 27-vertex 3-edge bridge upgrade by `scout-5`, #305)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py`)
- **Verdict:** **PASS (v2)** — upgraded 27-vertex `G` + Lemma 1 (3-edge bridge, zero intermediate moves on `u_1`/`u_2`) verified exhaustively by `notes/check-check-2-v2.py` across ALL `6^2`/`6^3` in `K_6`, ALL `9^2`/`9^3` in `G_{9,2}`, all `6` explicit `k=3,4,5` colourings `f_1, f_2`, and `G -> G_{5,2} -> G_{9,2}`, plus `verify.py` `ALL CHECKS PASS`! (Minor non-blocking note on L87/L91 wording retained.)

## 1. Primary-Source Verification (`arXiv:1412.3493v1`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1412.3493/MixingFinal.tex` (latin1):
  - `L230–256` (`defn:mt`): Exact definitions of `H`-mixing, `m(G)`, `m_c(G)` match `TARGET.md` L19–23 verbatim.
  - `L1664–1668`: Question 2 (*"Is it true that ceil(m_c(G)) = m(G) for every non-bipartite graph G?"*) matches `TARGET.md` L13–17 verbatim.

## 2. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `set`, `dict`; zero floats anywhere):
- Verified 25-vertex connected simple loopless non-bipartite graph `G`, `chi(G) = 3`, `G -> G_{5,2} -> G_{9,2}` (`chi_c(G) = 5/2`), Bridge Lemma common-neighbor lower bounds (`4` for `K_6`, `3` for `G_{9,2}`).
- Verified `m(G) = 6`: winding number `W` invariant across all `30` `3`-colourings of `C_5` + valid extensions `f_1, f_2` (`W = +3, -3`); frozen `L_4` in `K_4` and `L_5` in `K_5` with shifted extensions; full BFS on all `3,120` `K_6`-colourings of `C_5` (1 connected component).
- Verified `G_{9,2}`-mixing: Obs A (`54/54` ordered edges connected), Obs B (exhaustive pair disjointness check in `Z_9`), Lemma 3 (exact `9` valid configs out of `3^4 = 81`, all `9` explicit `PROOF.md` L77–85 recolouring paths valid to an adjacent pair), Lemma 4 (`180/180` ordered triangles connected, explicit `L94` 4-step flip and `L95` 2-step move, full BFS on all `7,560` `G_{9,2}`-colourings of `C_5` -> 1 connected component): **0 failures**.
- **Minor non-blocking prose note:** `PROOF.md` L79 & L83 say *"tail of (1) from step 1 onward"* / *"tail of (4)"*, whereas the explicit step counts and moves in parentheses (`4 steps: a_0->8, b_1->1, a_2->3, b_0->5` and `2 steps: a_0->8, b_0->1`) match `p1[2:]` and `p4[2:]` after the first move (`a_0->8`) and are 100% valid.

## 3. Finder's `verify.py` Comparison

- `PASS Step 1: G (25v) connected, non-bipartite, chi=3, chi_c=5/2, Bridge Lemma mins (4, 3)`
- `PASS Step 2: m(G) = 6 (not 3/4/5-mixing; K_6 edges=30, tris=120, C_5 homs=3120 all connected)`
- `PASS Step 3: Obs A (54 edges), Obs B (all pairs), Lemma 3 (all 9 L_4 paths), Lemma 4 (180 tris, 7,560 C_5 homs)`
- `ALL CHECKS PASS`
