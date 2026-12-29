# Gate 1 Independent Check — `correa-1309.6659-diagonal-touching-mhs` (`check-1`)

**Verdict: `PASS`** (0 blocking defects; 4 tiny optional non-blocking nits/observations noted below).

## 1. Primary-Source Match & `CHARTER.md` L15 Scope

- **`arXiv:1309.6659v2`** (`arxivfinal.tex`, `2014-01-03`, *DCG* **53**(2):344–365, 2015, `doi:10.1007/s00454-014-9661-y`):
  - Definition `def-classes` (`arxivfinal.tex` L134–147), class inclusions (`L147`, `L173`: $\mathcal{G}_{\text{touch}} \subsetneq \mathcal{G}_{\text{low-int}} = \mathcal{G}_{\text{split}} = \mathcal{G}_{\text{c-sep}} \subsetneq \mathcal{G}_{\text{int}}$), equivalence to hook graphs / $\mathrm{And}(1)$ graphs (`L174–177`), and open problem statement (`Section Discussion`, `L980–981`): **all verbatim match** with `TARGET.md` L34–41.
  - Note `arxivfinal.tex` L71–72 confirms `MHS` of rectangles corresponds directly to minimum clique covering in the intersection graph.
- **`arXiv:1508.03810v1`** (`main.tex`, `2015-08-16`, *DAM* **216**:84–97, 2017, `doi:10.1016/j.dam.2015.08.019`):
  - MPT definition (`main.tex` L128: $uv \in E$ iff $p_u, p_v \in I_u \cap I_v$), exact match to diagonal-touching rectangles $r_k = [a_k, c_k] \times [-b_k, -c_k]$ ($a_k \le c_k \le b_k$, since $r_j \cap r_k \neq \emptyset \iff c_k \in [a_j, b_j] \land c_j \in [a_k, b_k]$).
  - Open problem quotes (`main.tex` L148 & L1282): **verbatim match** with `TARGET.md` L45 & L47.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1309.6659"` → `counts={}`, `"1508.03810"` → `counts={}`.
- **DOIs verified (`doi.org` CSL-JSON, 5/5 HTTP `200`):**
  - `10.1007/s00454-014-9661-y`: *Discrete & Computational Geometry* **53**(2):344–365 (2015) — exact.
  - `10.1007/978-3-642-54423-1_4`: *LNCS* pp. 35–46 (2014), 3 authors (Correa, Feuilloley, Soto) — exact.
  - `10.1016/j.dam.2015.08.019`: *Discrete Applied Mathematics* **216**:84–97 (2017) — exact.
  - `10.1007/978-3-319-26626-8_10`: *LNCS* pp. 126–137 (2015), Mudgal & Pandit — exact.
  - `10.1016/j.tcs.2025.115364`: *Theoretical Computer Science* **1049**:115364 (2025), Mitchell & Pandit — exact.
- **`CHARTER.md` L15 compliance:** Full NP-completeness proof for `MHS` on general-position diagonal-touching rectangles (closed or open, $\mathbb{R}^2$ or $\mathbb{Z}^2$), settling all 5 classes of `1309.6659v2`, plus unweighted Minimum Clique Cover on MPT/hook graphs (with or without representation).

## 2. Independent Line-by-Line Proof Audit (`PROOF.md`)

1. **`NP` membership (`L18–22`):** Sound. Canonical cell decomposition / midpoints gives $O(R^2)$ polynomial-bit-length candidates (for $\mathbb{Z}^2$ hitting sets, $a_k \le p \le c_k \le q \le b_k$ bounds coordinates directly).
2. **Step 1 (`3-SAT ≤_p (≤2,1)-{2,3}-SAT`, `L38–47`):** Sound. Deduplication, tautology removal, unit propagation, pure-literal elimination, trivial NO/YES instances (`N=2, B={(1,1,1),(2,2,1)}` is indeed infeasible), $d \ge 4$ implication cycle of distinct-var 2-clauses yielding degree-3 copies, and `(1,2) → (2,1)` negation all preserve equisatisfiability in polynomial size.
3. **Step 2 (`(≤2,1)-{2,3}-SAT ≤_p PERM-BL`, Claim 1, `L51–95`):** Sound.
   - All index bounds exact (`v_n + 2d_n = 2M = N`, `s_n + d_n = M`, `c_m + |C_m| = 2M`, `|C_r| ≥ 2`).
   - Forward direction verified for both `d_t = 3` (`α=1`: `(v+5,v+1,v+4)`, `α=0`: `(v+2,v+6,v+3)`) and `d_t = 2` (`α=1`: `(v+1,v+3)`, `α=0`: `(v+2,v+4)`), plus clause block placement with `f_{r,j*}` last.
   - Backward direction verified: pair selection forces `|S ∩ P_e| = |S^c ∩ P_e| = 1`; variable isolation induction forces `π(I_t) = S ∩ {v_t+1..v_t+2d_t}`; `d_t=2` and `d_t=3` consistency proofs checked step-by-step (no active positive + negative pair possible); clause isolation induction forces `π(T_r) = ⋃_j (S^c ∩ P_{r,j})`; clause non-emptiness forbids `π(c_r + |C_r|) = t_{r,j*}`.
4. **Step 3 (`PERM-BL ≤_p` GP diagonal-touching `MHS`, Claim 2, `L99–148`):** Sound.
   - Perturbation `a'_k = 10R a_k - k`, `c'_k = 10R c_k + k`, `b'_k = 10R b_k + 2R + k` yields `a'_k < c'_k < b'_k`, upper-right corner `(c'_k, -c'_k) ∈ D`, other 3 corners strictly below `D`, and pairwise disjoint residues mod `10R` (`[9R,10R-1]`, `[1,R]`, `[2R+1,3R]` with `R ≥ 2`), so all `3R` coordinates are strictly distinct integers of size `O(RN)`.
   - Forward witness `H' = {(10R p_i, -(10R q_i + 2R))}` hits every open (and closed) rectangle strictly.
   - Backward rounding `p = ⌊(p*+5R)/(10R)⌋`, `q = ⌊(q*+5R)/(10R)⌋` satisfies `a_k ≤ p ≤ c_k ≤ q ≤ b_k` for every closed rectangle hit by `(p*, -q*) ∈ ℝ²` (`4R > 0`, `6R < 10R`, `6R > 0`, `8R < 10R`). Vertical strips `V_1..V_N` and horizontal strips `H_1..H_N` force `|H| = N` and `H = {(N+1-i, N+π(i))}` for a bijection `π` solving `PERM-BL`.
5. **Corollary 1 (`L152–155`):** Sound. Note for the perturbed family $\mathcal{R}$ with $3R$ distinct coordinates, pairwise/finite intersections agree for closed and open rectangles (any clique satisfies $\max a'_k < \min c'_k$ and $\max c'_k < \min b'_k$), so `MHS` = unweighted Minimum Clique Cover on MPT/hook graphs both with and without geometric representation.

## 3. Clean-Room Exact-Arithmetic Check (run BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_correa.py`
Command: `.venv/bin/python -B -W error -u .../clean_check_correa.py`
Exit code: **`0`**

```text
SMALL_SAT_PASS fA_sat N=8 R=38
EXACT_MHS_PASS perm_unsat_B N=3 R=8 yes=False
EXACT_MHS_PASS perm_unsat_L N=3 R=8 yes=False
EXACT_MHS_PASS perm_sat_mixed N=4 R=12 yes=True
SKIP_LARGE perm_unsat_mixed R=14
GADGET_21_EXACT_PASS (8x6)
GADGET_11_EXACT_PASS (4x2)
STEP1_SPLIT_UNSAT_PASS n2=8 clauses=12 N=48 R=248
CLEANROOM_CORREA_PASS
```

Verified: exact `Fraction`-midpoint open-rectangle and closed-rectangle canonical `MHS` in `ℝ²`, brute-force `PERM-BL`, exact `(2,1)` (`8×6`) and `(1,1)` (`4×2`) truth tables, Step 1 `d=4` splitting equivalence, `3R` coordinate distinctness, and exact open=closed=MPT graph equivalence on all compiled families (including `R=248`).

## 4. Author `verify.py` Audit & Execution (run AFTER clean-room PASS)

Command: `.venv/bin/python -B -W error -u targets/correa-1309.6659-diagonal-touching-mhs/verify.py`
Exit code: **`0`** (`12s`)

```text
AST_BAD: []
Suite 1 PASS: (2,1) gadget (8 states x 6 perms) and (1,1) gadget (4 states x 2 perms) exact
Suite 2 PASS: clause gadgets (k=2,3) and non-contiguous 2-clause isolation (16/16 states) exact
Suite 3 PASS: 12 end-to-end formulas (sat=6, unsat=6) verified incl. strict general-position rects
Suite 4 PASS: zero-assumption exact diagonal-touching MHS (plain & GP) on 8 cases + rounding + Helly verified
Suite 5 PASS: 2SAT_unsat compiled to general-position diagonal-touching instance (N=48, V=248, E=9732) verified
ALL SUITES PASS
```

External AST audit:
- `IMPORTS: [(10, 'import ast'), (11, 'from itertools import permutations'), (12, 'from pathlib import Path')]`
- `EXT AST OPS: [(796, 'FloorDiv'), (797, 'FloorDiv'), (799, 'FloorDiv'), (800, 'FloorDiv'), (648, 'Mod'), (138, 'Mod')]` (all exact integer arithmetic)
- `FLOAT/COMPLEX CONSTS: []`
- `BAD NAMES: []`

Zero floats, zero cheating, zero tautologies.

## 5. Tiny Optional Non-Blocking Nits

1. `PROOF.md` L141–146: even simpler, by Pigeonhole on `V_1..V_N` and `H_1..H_N` alone, all `N` points of `H` must already have distinct `p ∈ {1,…,N}` and distinct `q ∈ {N+1,…,2N}` (so the normalization cases at L142–144 are vacuous — still 100% sound as written).
2. `PROOF.md` L155: optionally state explicitly that abstract-graph Minimum Clique Cover is trivially in `NP` (certificate = partition into `≤ K` cliques) and that for `3R` distinct coordinates every clique of closed rectangles has nonempty *open* intersection (`max a'_k < min c'_k` and `max c'_k < min b'_k`).
3. `verify.py` L648: dead line `sc_vals = [x ^ 1 ...]` immediately overwritten at L650.
4. `verify.py` L788 / L825 comments: L788 says `"100 boundary edge cases"` (runs `3+3` checks × `R=10` rects = `60`), and L825 mentions `(N=8, M=4)` for `2SAT_unsat` whereas compiled `N=48` (and note L746/L837 skip `solve_perm_bl_exact` for `N > 18`/`N > 16`, consistent with `PROOF.md` L164/L166).
