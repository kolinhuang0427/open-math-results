# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/gurski-1202.4160-1sirs-ordering/` (`arXiv:1202.4160v4`, *IJFCS* **28**(1):39–60, Jan. 2017, `doi:10.1142/s0129054117500046`, `corr.tex` Sec. 6 `L1954–1955`)
**Verdict:** **PASS** (0 blocking defects; 2 tiny optional polish nits listed below)

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:1202.4160` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2012-02-19, `v2` 2014-11-02, `v3` 2016-03-25, `v4` 2016-06-27; `corr.tex`, 2032 lines).
- CrossRef `https://api.crossref.org/works/10.1142/s0129054117500046` confirms authors (Frank Gurski, Patrick Gwydion Poullie), title (*Interval Routing Schemes for Circular-Arc Graphs*), Volume `28`, Issue `01`, `page: '39-60'`, Jan. 2017 (`c=0`).
- `TARGET.md` L18 quotes `corr.tex` `L1954–1955` verbatim (character-for-character match).
- All definitions cited match `corr.tex`: strict circular-arc (`L383–385`), clique-cycle / `lc(v)` / `rc(v)` (`Def. 2.4`, `L420–439`), counter vertices (`Def. 2.6`, `L489–496`), reaching to the right (`Def. 2.8`, `L510–521`), `1`-SIRS (`Def. 2.10`, `L746–773`), Listing 1 `pseudoLabeling` (`L917–935`, ascending right-clique reach at `L926`).
- **CHARTER.md L15 compliance:** Complete positive resolution (`YES`) of `L1954–1955` via an explicit 8-vertex, 13-edge strict circular-arc graph admitting a `1`-SIRS whose Listing 1 output fails across all circular-arc models and all choices of `z, f`.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **Section 1 (Graph & strict circular-arc model):** Undirected, simple, 8 vertices, 13 edges, `max deg = 5 < 7` (`dom = ∅`), all 8 closed neighborhoods distinct (no true twins), automorphism `σ = (1 2)(3 5)(4 7)` fixing `0, 6`, induced `C_4 = (1, 2, 7, 4)` (not chordal, hence not interval). Closed arc model on `ℝ/6ℤ` realizes `G` with exact gap `≥ 1/2` between non-adjacent arcs.
- **Section 2 (Explicit `1`-SIRS on `L* = (0, 3, 6, 5, 4, 1, 2, 7)`):** Distance matrix exact; all 26 directed edge ring-intervals partition `V \ {v}` disjointly, omit `v`, and route every one of the 56 ordered pairs along a shortest path.
- **Section 3 (Unique clique-cycle lemma):** All 6 maximal cliques `M_0..M_5` are forced into `𝒴` (and hence `𝒳`) in every arc model: `N(1)∩N(2)=N(2)∩N(7)=N(1)∩N(4)=∅` force `M_0, M_1, M_5`, and cutting `S^1` at `p_{12} ∈ arc(1) ∩ arc(2)` leaves an interval model of `G - {1, 2}` where Helly's theorem on `ℝ` forces `M_2, M_3, M_4`. Contiguity of vertex intervals forces `M_5 - M_0 - M_1` and `M_1 - M_2 - M_3 - M_4 - M_5` (unique up to reversal). No counter vertices in either orientation.
- **Section 4 (Failure of Listing 1):** `dom = ∅` and starting clique `f` does not change the cyclic permutation. All `lc` buckets have strictly distinct right-clique reaches, giving only `L_1 = (2, 7, 3, 6, 0, 4, 5, 1)` (under `C_1`) or `L_2 = σ(L_1) = (1, 4, 5, 6, 0, 7, 3, 2)` (under `C_2`). At `v = 6` in `L_1`, `fe(6, 1) = {4}` and `fe(6, 5) = {5}` conflict on `[4, 1] = {4, 5, 1}`; `L_2` fails symmetrically at `v = 6` (and `v = 3 = σ(5)`).

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_gurski.py`, zero floats, exact `Fraction`, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_GURSKI_PASS`.
  - Verified graph/automorphism/arc model (`min_gap=1/2`), induced `C_4`, distance matrix, 56/56 `1`-SIRS on `L*`, exhaustive `2^8 - 1` maximal cliques, all `5! = 120` cyclic orders, zero counter vertices, Listing 1 across all `f`, and exhaustive backtracking confirming `v=6, 5` fail in `L_1`, `v=6, 3` fail in `L_2`, and all 8 vertices pass in `L*`.
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/gurski-1202.4160-1sirs-ordering/verify.py` → exit `0`:
    - `Suite 1 (Graph, Induced C4, Arc Model & Clique-Cycle): PASS`
    - `Suite 2 (Explicit 1-SIRS & 56/56 End-to-End Shortest Paths): PASS`
    - `Suite 3 (Helly-Forcing, Unique Clique-Cycle & Zero Counter Vertices): PASS`
    - `Suite 4 (Listing 1 Exhaustive Failure on ALL Clique-Cycles & Brute v=6): PASS`
    - `ALL SUITES PASS`
  - External AST audit: `IMPORTS: [('collections', 26), ('fractions', 27), ('itertools', 28)]`, `AST_BAD: [('OP', 'Div', 0), ('OP', 'Div', 0)]` — both `Div` ops are on `verify.py` L167 dividing exact `Fraction` sums by `2` (stays exact `Fraction`, zero float).

## 4. Non-Blocking Optional Polish Nits

1. `PROOF.md` L119 parenthetical: `"either 6 or 0"` → **`"either 6 or 5"`** (since `fe(5, 0) = {4, 6}` is allowed, while wrapping `[4, 1]` through `5` is forbidden; main `v = 6` proof is unaffected).
2. `verify.py` L167: replace `(... ) / 2` with `(...) * F(1, 2)` to eliminate the two exact-`Fraction` `ast.Div` nodes.
