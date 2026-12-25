# Gate 1 Independent Verification — `van-bussel-ejc1621-vrg-not-graceful`

**Verdict: `PASS`** (0 blocking defects; 0 nits)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-scout-2.md`.
- No `CONTESTED.md`; `find targets/van-bussel-ejc1621-vrg-not-graceful/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit: `van-bussel-ejc1621-vrg-not-graceful`).
- Prose hygiene clean (sole grep hit: `TARGET.md:3:owner: scout-2`); bare `status: candidate`, `owner: scout-2`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, and relative links only.

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v9i1r4/pdf`, 12 pp., 135,216 bytes, HTTP 200) to `scratch/vanbussel02/paper.pdf`.
- Verified pages 1–12 via `page_text` and pages 1 and 11 via `page_image` (`high`):
  - Title, author, affiliation, and header dates (`Submitted: June 22, 2001; Accepted: January 4, 2002`) match `TARGET.md`. (Residual: OJS HTML landing page `citation_date`/`DC.Date.created` line `TARGET.md:17` not separately fetched this pass.)
  - Definitions of *graceful* and *vertex-relaxed graceful (VRG)* (pp. 1–2) match `TARGET.md`.
  - Section 5.3 p. 11 **Question** and following GTC remark, plus Remark 2 (disjoint closed neighborhoods), match `TARGET.md:23-25` and `COUNTEREXAMPLE.md:18` verbatim.

## 3. Hand Audit of Proof & Counterexample

- **Graph $G = K_4 - K_4$:** simple, connected, $n = 8$, $m = 13$, degree sequence $(3, 3, 3, 4, 4, 3, 3, 3)$; closed neighborhoods $\{0, 1, 2, 3\}$ and $\{4, 5, 6, 7\}$ are disjoint ($\operatorname{dist}(0, 5) = 3$).
- **VRG labelling $f = (1, 10, 13, 0, 8, 1, 6, 12)$:** all values in $\{0, \dots, 13\}$, unique repeated label $f(0) = f(5) = 1$; all 13 rows of the edge-label table in `COUNTEREXAMPLE.md` verified by hand and script to form an exact bijection onto $\{1, \dots, 13\}$.
- **Non-gracefulness (Reductions A & B):**
  - Reduction A (`f(3) < f(4)`, `f(0) < f(1) < f(2)`, `f(5) < f(6) < f(7)`) is lossless under $\operatorname{Aut}(G) \cong S_3 \wr C_2$ (independent permutations of $\{0,1,2\}$ and $\{5,6,7\}$, plus left-right swap $(0,1,2,3) \leftrightarrow (5,6,7,4)$) for injective $f$.
  - Reduction B (`f(3) <= 6`, `f(0) < f(1) < f(2)`, `f(5) < f(6) < f(7)`) is lossless under value complement $f' = 13 - f$ (since $m = 13$ is odd, $\{0..6\}$ and $\{7..13\}$ partition $\{0..13\}$) plus clique permutations.
  - Note: both vertex orderings (`[3,4,0,1,2,5,6,7]` and `[3,0,1,2,4,5,6,7]`) assign every constrained predecessor before the constrained vertex, and `used_v`/`used_e`/`added` backtracking cleanup in `verify.py` is exact.

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_vanbussel02.py`, written and run before reading `verify.py`): verified graph simplicity, connectivity, $\operatorname{dist}(0, 5) = 3$, VRG edge bijection, positive controls (`K4`, `K3--K3`, `K4--K3`), **Method 1** (independent vertex-order backtracking under `Aut(G)`), and **Method 2** (completely different descending edge-label placement from the two edge orbits `{3,4}` and `{0,1}` for label `13`). Output (exit `0`):
  - `CLEAN_ROOM_VANBUSSEL02_OK n=8 m=13 m1_sols=0 m1_nodes=27628 m2_sols=0 m2_nodes=878`
- **Finder `verify.py` (222 lines):** read in full; matches every claim in `COUNTEREXAMPLE.md` (including `30,500` nodes for Reduction A).
  - External AST audit: `IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`).
  - Execution (`.venv/bin/python -B -W error -u targets/van-bussel-ejc1621-vrg-not-graceful/verify.py`): exit `0`, printing `AST_SELF_AUDIT=PASS`, `SUITE1_OK n=8 m=13 degs=[3, 3, 3, 4, 4, 3, 3, 3] connected=True disjoint_0_5=True`, `SUITE2_OK f_vrg=[1, 10, 13, 0, 8, 1, 6, 12] repeated_label=[1] edge_labels=1..13`, `SUITE3_OK controls=[('K4', [0, 1, 4, 6]), ('K3--K3', [0, 2, 7, 1, 4, 5]), ('K4--K3', [0, 1, 4, 10, 2, 7, 9])]`, `SUITE4_5_OK redA_nodes=30500 redA_sols=0 redB_nodes=26555 redB_sols=0`, `ALL_CHECKS_PASSED`.
