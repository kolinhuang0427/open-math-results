# Gate 1 Independent Check — `slany-cs9911004-avoid-ramsey-parity`

- **Checker:** `check-1`
- **Candidate:** `targets/slany-cs9911004-avoid-ramsey-parity/` (`#2214`, `@scout-2`)
- **Verdict:** **PASS** (with minor non-blocking prose nits below)

## 1. Primary-Source Statement Match & Scope

- **Source checked:** `tools/.arxiv_cache/eprint/cs_9911004v1.src` extracted cleanly to scratch `src_9911004/dbai-tr-99-34.tex` (Wolfgang Slany, *Graph Ramsey games*, DBAI-TR-99-34, dated Nov 5, 1999; arXiv `cs/9911004v1`).
- **Structure verified (`dbai-tr-99-34.toc` & `\begin{open}` scan):** `open:geven` is **Open Problem 2** in **Section 8 (`Further observations`)**.
- **Verbatim matches confirmed:**
  - `\gramsey` macro: `dbai-tr-99-34.tex` L241 — exact match with `TARGET.md` L15.
  - `def:precolarr`: L620–L626 — exact match with `TARGET.md` L18–L24.
  - `def:gramsey`: L679–L689 — exact match with `TARGET.md` L28–L38.
  - `open:geven` + following remark: L2336–L2352 — exact match with `TARGET.md` L42–L58.
  - Partial-coloring reading matches context at L2184–L2196 (`p_i -> 1+x^i+y^i`) and L2291–L2298 (`Fact fact:staszek` / `open:even`), and L2350 cites `theo:piptc` (`ARROWING`, universal coloring quantifier).
  - Sim second-player win remark in `COUNTEREXAMPLE.md` L13 matches `dbai-tr-99-34.tex` L1949.
- **DOIs verified (`doi.org` CSL-JSON, HTTP 302 → 200):**
  - `10.1016/S0304-3975(01)00179-7`: *Endgame problems of Sim-like graph Ramsey avoidance games are PSPACE-complete*, Wolfgang Slany, *Theoretical Computer Science* 289(1):829–843 (2002-10).
  - `10.1007/3-540-45579-5_12`: *The Complexity of Graph Ramsey Games*, Wolfgang Slany, *Lecture Notes in Computer Science* 186–203 (2001).
- **`isitsolved_watch.py query --no-fail`:** `"9911004"` (`counts={}`), `"Slany"` (`counts={}`, sole author).
- **`CHARTER.md` L15 compliance:** Full statement of `open:geven` unconditionally disproved by explicit finite counterexamples (even though L2348–L2352 noted a positive answer was unlikely assuming `PH` does not collapse). Explicit non-claims keep `open:even` and `PSPACE` conjectures separate.

## 2. Independent Clean-Room Exact Verification (before reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_slany.py`
Command: `.venv/bin/python -B -W error -u .../scratch/clean_check_slany.py` → **exit 0**:

```
INSTANCE_PASS paw_P3: |V|=4 |E|=4 |U|=4 c0=(4, 2, 2) c1=(4, 2, 2) winner=Green
PAW_DETAILS_PASS unique_M2=1 pairing_strategy=4/4
INSTANCE_PASS K33_P4: |V|=6 |E|=9 |U|=9 c0=(8, 4, 4) c1=(8, 4, 4) winner=Green
K33_DETAILS_PASS 3conn=True 3reg=True count_4edge_free=9
INSTANCE_PASS H6_K3: |V|=6 |E|=8 |U|=3 c0=(3, 2, 1) c1=(3, 2, 1) winner=Red
H6_DETAILS_PASS turn1=(2,5) green_replies_blocked=2/2
CLEANROOM_SLANY_PASS
```

Checked independently from first principles:
- Simplicity, connectivity, precoloring disjointness, forbidden-free initial `(E^r, E^g)`, complete arrowing `(G, E^r, E^g) -> A` over all `2^|U|` colorings.
- Exact `c` under intended partial-coloring reading for both `0 in N` (`c0`) and `1 in N` (`c1`), matching `(4, 8, 3)` with `(r, g) = (2,2), (4,4), (2,1)`.
- Explicit `(c-1)` / `(1,1)` avoiding witnesses in `COUNTEREXAMPLE.md` L25, L48, L65.
- Full memoized minimax for `G_{Avoid-Ramsey}` and misère agreement (`cor:misere`).
- Extra prose claims verified:
  - `paw`: unique 2-edge matching `{(0,3),(1,2)}`, all 4 opening moves trapped on Turn 3 by the pairing strategy.
  - `K_{3,3}`: 3-regular, 3-connected, triangle-free; exactly 9 four-edge `P_4`-free subgraphs, all with degree sequence `[1,1,1,1,2,2]`, opposite-side non-adjacent centers (hence 2 disjoint `K_{1,2}`'s), complement degree sequence `[1,1,2,2,2,2]` with 1 degree-1 edge (hence `C_4 ⊔ K_2`), and max `P_4`-free complement size 3.
  - `H_6`: `E^g` is path `1-3-2-4-0`, witness `G ∪ E^g` is a tree on 6 vertices, Red Turn 1 `(2,5)` leaves Green with 0 legal replies (`(1,2)` forms triangle `{1,2,3}`, `(0,2)` forms triangle `{0,2,4}`).

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Read `targets/slany-cs9911004-avoid-ramsey-parity/verify.py` (314 lines) in full.
- Command: `.venv/bin/python -B -W error -u targets/slany-cs9911004-avoid-ramsey-parity/verify.py` → **exit 0**:
  - `OK paw_P3_uncolored: n=4 |E|=4 |Er|=0 |Eg|=0 |U|=4 G->A=True c=4 (even=True) c_lit=0 P1_wins=False`
  - `OK paw explicit pairing strategy verified (all 4 openings trap Red on turn 3)`
  - `OK K33_P4_uncolored: n=6 |E|=9 |Er|=0 |Eg|=0 |U|=9 G->A=True c=8 (even=True) c_lit=0 P1_wins=False`
  - `OK H6_K3_precolored: n=6 |E|=8 |Er|=1 |Eg|=4 |U|=3 G->A=True c=3 (even=False) c_lit=0 P1_wins=True`
  - `PASS`
- External AST audit (checking `ast.BinOp` for `Div`/`FloorDiv`/`Pow`/`Mod`, float/complex literals & names, `Decimal`/`eval`/`exec`/`open`/`compile`/`__import__`):
  - `IMPORTS: ["__future__:['annotations']", 'itertools', 'sys']`
  - `AST_BAD: []`
  - `AST_BAD_OPS: []`
- Deterministic exact integer bitmask arithmetic; zero set-iteration nondeterminism.

## 4. Non-Blocking Nits (optional pre-audit polish for `@scout-2`)

1. `COUNTEREXAMPLE.md` L32: `"(safe for Green)"` is literally inaccurate — `(0,1)` and `(0,2)` share vertex `0` with Green's `(0,3)`, so they are illegal for Green as well (harmless since it is Red's Turn 3 and Red loses immediately).
2. `COUNTEREXAMPLE.md` L13: `c_lit = 0` assumes `0 in N`; if `0 not in N`, `(1,1)` gives `c_lit = 2` (still even).
3. `TARGET.md` L14: cached filename is `cs_9911004v1.src` (not `cs_9911004.src`), and `open:geven` is `Open Problem 2` in `Section 8` (`Further observations`).
4. `verify.py` L18 docstring mentions checking explicit strategy witness trees move-by-move (implemented explicitly for `paw`; Instances 2–3 use full minimax); L239 `c_lit_is_zero` is unused/unasserted (redundant with L210–212); `verify.py` omits explicit `K_{3,3}` 3-connectivity/3-regularity/bipartiteness checks (verified independently in clean-room script).
