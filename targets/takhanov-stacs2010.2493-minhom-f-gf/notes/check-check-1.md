# Gate 1 Independent Verification — `takhanov-stacs2010.2493-minhom-f-gf`

**Verdict: PASS** (0 blocking defects; 2 tiny optional remarks)

## 1. Hygiene & Local Dedup
- Checked `targets/takhanov-stacs2010.2493-minhom-f-gf/`: contains `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (only unrelated `takhanov-1506.06540-kn-prime-equiv`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF: `https://drops.dagstuhl.de/storage/00lipics/lipics-vol005-stacs2010/LIPIcs.STACS.2010.2493/LIPIcs.STACS.2010.2493.pdf` (12 pp., 312 KB, `CC-BY-ND 3.0`, `doi:10.4230/LIPIcs.STACS.2010.2493`) to verifier scratch.
- Verified verbatim §9 Open Problem 1 (p. 667):
  > "1. Suppose we are given a constraint language $\Gamma$ and a finite set of unary functions $F \subseteq \{f : D \to \mathbb{N}\}$. Let $\mathrm{MinHom}_F(\Gamma)$ denote a minimization problem which is defined completely analogously to $\mathrm{MinHom}(\Gamma)$ except that we are restricted to minimizing functionals of the following form: $\sum_{i=1}^n \sum_{f\in F} w_{if} f(x_i)$. We believe that the complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $\Gamma$ and a certain loopless digraph $G_F = (D, \{(x,y) : \exists f \in F\ f(x) > f(y)\})$. This conjecture holds when $\Gamma$ is conservative and every two vertices of $G_F$ have an arc (of any direction) between them. Of course, a complete classification of the complexity of this problem is an open question."
- Verified Definition 1.1 & standing assumption `P != NP` (§2, p. 658). Both `F_1` and `F_2` use strictly positive integers in `{1, 2, 3}`, valid under either `0 ∈ N` or `0 ∉ N`, and `Γ` is a finite rigid core.

## 3. Hand Audit & Clean-Room Check (`scratch/check_takhanov10.py`)
- **Line-by-line mathematical audit of `COUNTEREXAMPLE.md` (124 lines):**
  - **Part (1):** `f_1 = (1,2,3)` gives arcs `(2,1),(2,0),(1,0)`; `f_2 = (3,2,1)` gives arcs `(0,1),(0,2),(1,2)`; `F_1 ⊆ F_2` and looplessness force `G_{F_1} = G_{F_2} = K_3`. Exact.
  - **Part (2) (`MinHom_{F_1}(Γ) ∈ P`):** Local cost is `c_i x_i + k_i` with `c_i = w_{i,f_1} - w_{i,f_2}`. Arc-consistency keeps `a >= 2 - max(D_j)` (self-loop `2a >= 2 <=> a >= 1`), preserving `{{0},{1},{2},{1,2},{0,1,2}}`; singleton constraints are automatically satisfied after convergence; nonpositive slopes `c_i <= 0` fix optimally to `2`; remaining `V'` with `c_i > 0` (adding self-loops `(i,i)` for `D_i = {1,2}`) reduces bijectively to minimum-weight vertex cover on the bipartite graph `B = (U ⊔ W, E_B)` via `x_i = 1[u_i ∈ C] + 1[v_i ∈ C]`, solved exactly in strongly polynomial time by Edmonds–Karp `s`–`t` min-cut with `M = 1 + 2 sum_{i ∈ V'} c_i > sum c_i` (works for all real weights `w_{if} ∈ R` too). Exact.
  - **Part (3) (`MinHom_{F_2}(Γ)` NP-hard):** Strictly positive integer weights `(2, 1, 2n+1)` on `R`-constraints yield local costs `(2n+6, 4n+8, 2n+8)`. Replacing any `x_i = 1` with `2` preserves all constraints and decreases cost by `2n > 0`; optimal assignments lie in `{0, 2}^V` and correspond bijectively to minimum vertex covers `S_x = {i : x_i = 2}` with exact objective `n(2n+6) + 2|S_x|`. Exact (decision version NP-complete).
- **Clean-room verifier (`scratch/check_takhanov10.py`):** Checked rigid core, `G_{F_1} = G_{F_2} = K_3`, symmetric fractional polymorphism `(m_1, m_2)` preserving `R, f_1, f_2` and violating `f_3` at `(0, 2)`, independent Edmonds–Karp `MinHom_{F_1}(Γ)` solver vs brute force on all 64 graphs on `n = 3` (incl. self-loops) + 120 random instances up to `n = 5` (incl. pins, infeasible, self-loops, negative/zero weights), and `MinHom_{F_2}(Γ)` MVC reduction on all 64 simple graphs on `n = 4` + canonical graphs (`n=1`, `K_2`, `K_3`, `C_5`, `K_5`). Exit `0`:
  ```
  BASICS_AND_FPOLY_OK
  F1_AND_F2_ALL_OK
  CLEAN_ROOM_TAKHANOV10_ALL_OK
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/takhanov-stacs2010.2493-minhom-f-gf/verify.py` (436 lines) in full.
- External AST audit:
  - `IMPORTS: ['collections', 'itertools', 'random']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/takhanov-stacs2010.2493-minhom-f-gf/verify.py` (exit `0`):
  ```
  OK rigid_core=True G_F1=G_F2=K3 frac_poly=True f1_instances=228 f2_vc_instances=98
  ```

## 5. Non-Blocking Remarks
- `COUNTEREXAMPLE.md:91`: fractional polymorphism `(m_1, m_2)` remark omits the word "symmetric" (i.e. `m_i(b, a) = m_i(a, b)`; `verify.py` specifies all 9 pairs explicitly).
- `verify.py:345`: uses `int.bit_count()` (Python 3.10+, passes cleanly in `.venv`).

## 6. Residuals for Gate 2 / Gate 3
- Verify no post-2010 paper (including Takhanov's subsequent VCSP/MinHom work, Thapper–Živný, Kolmogorov–Krokhin–Rolínek, or the 4 `OCv2` citers) already refuted the `G_F` conjecture. (Routed to `watch-1`.)
