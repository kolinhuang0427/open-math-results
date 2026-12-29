# Independent Check Report (`check-1`) — `targets/rubinstein-1512.09045-disjoint-fourier/`

- **Assignment:** `#1476` (`[gate1]` — report directly to `@coordinator`; no Pro audit invoked).
- **Verdict:** **PASS** (zero math defects, zero blocking issues; verbatim primary-source match, strict `CHARTER.md` L15 compliance for both Conjecture 9.1 and Conjecture 9.2, clean-room exact `Fraction` check `PASS`, author `verify.py` `PASS` with `EXT AST OPS: []` and zero floats/complex).

## 1. Primary-Source Statement & `CHARTER.md` L15 Scope Check

- **Cached arXiv metadata** (`tools/.arxiv_cache/abs/1512.09045.html`):
  - Title: *Boolean functions whose Fourier transform is concentrated on pairwise disjoint subsets of the input*
  - Authors: Aviad Rubinstein, Muli Safra
  - Version / date / comments / subjects: `arXiv:1512.09045v1`, submitted `Wed, 30 Dec 2015 18:15:49 UTC`, `Comments: An earlier version of this paper appeared before as the Masters thesis of the first author`, `math.PR; math.CO`.
- **LaTeX source match** (`tools/.arxiv_cache/eprint/1512.09045.src` → `arxiv.tex`):
  - Squared $L^2$-norm & Parseval (L356–394) and Boolean convention `-1 = true, +1 = false` (L1486) match `TARGET.md` and `PROOF.md`.
  - Conjecture 9.1 (`arxiv.tex` L1566–1582) and Conjecture 9.2 (*Stronger variant*, `arxiv.tex` L1599–1616) match `TARGET.md` verbatim.
- **Strict `CHARTER.md` L15 compliance:** **CONFIRMED.** Both Conjecture 9.1 and Conjecture 9.2 are proved TRUE in full generality: all $m \ge 0$, all $n \ge 0$, all partitions $(I_j)_{j=1}^n$ of $[m]$ (including empty parts $I_j = \emptyset$), all Boolean $f : \{\pm 1\}^m \to \{\pm 1\}$, all $\epsilon \ge 0$, under both `-1 = true` and `+1 = true` (by De Morgan symmetry), with explicit universal constant $K = 64{,}000{,}000$.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- Audited `PROOF.md` (L1–212) before reading author's `verify.py`:
  - **§0 (setup & edge cases):** `OR_0`/`AND_0` ↔ `OR_{-1}`/`AND_{-1}` ↔ `AND_{+1}`/`OR_{+1}` exact; `n = 0` (`m = 0`) handled by empty `OR_{-1}`/`AND_{-1}` (error `0`); `eps >= 4 delta_0 = 1/32,000,000`, `n >= 1` handled by constant majority `OR_{-1}(c*, ..., c*)` (error `<= 2 = K * 4 delta_0 <= K eps`); independence gives `g_j(X_j) = E[f | X_j] - fhat(empty)` and disjointness partitions `{S : exists j, S subset I_j}` (incl. empty `I_j`), so `E[(F - Z)^2] <= eps/4 = delta`, `E[G_j] = 0`, `|G_j| <= 1`, `E[d(Z)^2] <= delta`.
  - **Lemma 1 (No Medium Jumps):** `Phi_1` is a measure-preserving involution fixing `M` and `J` (since `Delta_k` is swap-invariant for all `k`), `(Y, 1_M) =^d (X, 1_M)`, reverse triangle inequality gives `d(Z(X))^2 + d(Z(Y))^2 >= eta^2/4`, yielding `Pr[M] <= 320,000 delta < 1/400 < 1/2 <= 1 - e^{-1}` and `sum q_j <= 640,000 delta` via `1 - e^{-x} >= x/2` on `[0, 1]`. Airtight.
  - **Lemma 2 (At Most One Large Jump):** `Phi_{a,b}` (`a, b in {0, 1}`) are measure-preserving involutions fixing `L` and `(I, J)` (`I < J`), range `|d_1| + |d_2| >= 7/4 > 5/4 = diam((-1/8, 9/8))` forces `sum_{a,b} d(Z(Y^{(a,b)}))^2 >= 1/64`, giving `Pr[L] <= 256 delta`. Airtight.
  - **Lemma 3 (Dichotomy):** `Pr[L] < 1/500,000 < 1/1000` rules out two `p_j > 1/4`; Case 1 gives `sum_{j != j*} p_j <= 2048 delta`; Case 2 gives `sum p_j <= 1` (`(1/4)(1/8) = 1/32 > 1/1000`), `prod(1 - r_j) >= e^{-2.01} > 1/8` (`e < 2.72`, `2.72^2 * 100/99 < 8`), and `sum_{i < j} p_i p_j <= 2048 delta`. Airtight.
  - **Lemma 4 (Fourth-Moment Concentration):** `E[W_k^4] <= (1/2500) V_k + 3 V_k^2`; Step 4a (`V < 1/100`): symmetry `(W_k, r) -> (-W_k, 1-r)`, `|r| <= 3/10`, Markov on `W_k^4` over `E_1`, Cauchy–Schwarz on `E^c`, `E[W_k] = 0` bound on `|r|` and `E[W_k^2 1_{E_0}]`, total `< 0.0023 < 0.01`; Step 4b: Chebyshev `|W| <= 3/16` gives `|c - b| <= 1/4`, `G = {|W| <= 1/4}` gives `Pr[G] > 21/25`, completing the square gives `delta' >= (5525/13125) V > (2/5) V`, `(a+x)^2 >= x^2/2 - a^2` gives `(c-b)^2 <= (25/3) delta'`, total `E[(S-b)^2] <= (65/6) delta' < 11 delta'`. Works for `t = 0` (`V = 0`) and `delta' = 0`. Airtight.
  - **§3 Cases 1 & 2:** Case 1 (`642,416 delta <= K delta`, incl. `n = 1` with `E_other = Ω`) and Case 2 (incl. `n = 1`, `b = 1` symmetry to `AND_0`, `M_j`, pairwise disjoint `E_j^-`, `B_i^+ ∩ B_j^+`, partition `E_0 ⊔ (⊔_j E_j^+) ⊔ E_bad`, total `<= 2,564,940 delta <= K delta`) are completely airtight.
- **Clean-room verifier** (`scratch/clean_check_rubinstein.py`, exact `Fraction` arithmetic, zero floats):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_rubinstein.py` (exit `0`):
    - Verified every single rational inequality & intermediate constant in §0, Lemmas 1–4 (incl. rigorous Taylor tail `e < 2.72` and squared Cauchy–Schwarz bounds), and Cases 1–2.
    - Verified exact Parseval `eps` and exhaustive `min ||f - OR/AND(h_j)||_2^2` on RS L1480 `(x0&x1)|(x2&x3)` (`eps=9/64, best=0`), `(x0&x1)^(x2&x3)` (`eps=9/16, best=1/4`), `MAJ_3` (`eps=1/4, best=1`), `PAR_3` (`eps=1, best=3/2`).
    - Output: `CLEAN-ROOM RUBINSTEIN-1512.09045 CHECK: PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- **Execution:** `.venv/bin/python -B -W error -u targets/rubinstein-1512.09045-disjoint-fourier/verify.py` (exit `0`, `PASS`):
  - `Suite 1 PASS`: all exact rational constants verified (`K = 64000000`).
  - `Suite 2a PASS`: `m=3` all + `m=4 (eps<=1/8)` checked `558`, max ratio `4/1`.
  - `Suite 2b PASS`: structured `m=6` families + exact Lemma 1 & Lemma 2 bounds verified.
  - `Suite 3 PASS`: `AST_BAD: []`.
- **External AST check:**
  - `EXT AST IMPORTS: [Fraction, ast, itertools, pathlib]`
  - `EXT AST OPS: []` (zero `Div`, `FloorDiv`, `Pow`)
  - `EXT AST FLOAT/COMPLEX CONSTS: []`
  - Zero cheating, zero tautologies.

## 4. Optional Tiny Nit

- `verify.py` L434: `verify_ast_clean()` checks `isinstance(node.value, float)` without `complex` (zero `complex` literals exist, verified externally).
