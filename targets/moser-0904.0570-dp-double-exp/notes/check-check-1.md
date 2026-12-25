# Gate 1 Independent Verification: `moser-0904.0570-dp-double-exp`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:0904.0570` (`scratch/src_0904.0570/arxiv.tex`), Moser & Schnabl, *The Derivational Complexity Induced by the Dependency Pair Method*, *LMCS* 7(3:1):1–32, 2011 (`doi:10.2168/LMCS-7(3:1)2011`).

## 1. File & Hygiene Checks
- `targets/moser-0904.0570-dp-double-exp/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*0904.0570*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `arxiv.tex`:
- `DP(R)` and Proposition `p:DPbasic` (`arxiv.tex:465–495`): `{ l^# -> u^# | l -> r in R, u subterm r, root(u) in D, u not proper subterm l }`. Matches `PROOF.md:6–7`.
- Theorem `thm:elemwall` (`arxiv.tex:1485–1495`): `f(n) := max{ dh(t^#, ->_{DP(R)/R}) | |t| <= n }`, `dc_R(n) <= 2^{2^{n * 2^{D * (f(n) + 2)}}}`. Matches `TARGET.md` and `PROOF.md`.
- Example `ex:dplowerbound` and conjecture (`arxiv.tex:1538–1585`): `"Hence, we conjecture that the upper-bound given in Theorem~\ref{thm:elemwall} can be improved to a double exponential one."` Matches verbatim.

## 3. Hand Audit of `PROOF.md`
Checked every lemma and edge case line by line:
- **Section 1 & Lemma 1 (Budget monotonicity, `PROOF.md:14–36`):** Well-definedness of `b(t)` via Proposition `p:DPbasic` and König's lemma holds since `R` and `DP(R)` are finite and marked symbols cannot occur in `R`. Part (1) (`u ->_R u'` at `p != eps` gives `b(u') <= b(u)`) prepends `u^# ->_R (u')^#` into the first `->_R^*` segment of a maximal `->_{DP(R)/R}` step. Part (2) (`u = l\sigma`, `r_0 <= r`, `root(r_0) in D`, `r_0 not proper subterm l`) gives `l^# -> r_0^# in DP(R)`, so `u^# ->_{DP(R)} (r_0\sigma)^#` and `b(u) >= 1 + b(r_0\sigma)`. Note that `l` and `r_0` are non-variable, so `(l\sigma)^# = l^#\sigma` and `(r_0\sigma)^# = r_0^#\sigma`. Sound.
- **Section 2 & Lemma 2 (`PROOF.md:40–72`):** `A_0 = 2^K`, `A_b = (2 A_{b-1})^K` (`K >= 1`), strictly increasing powers of 2. `w(x) = 1`, `w(c(t)) = 1 + sum w(t_i)`, `w(g(t)) = A_{b(t)} (1 + sum w(t_i))`. Part (1) subterm monotonicity, Part (2) `sum M^{s_i} <= M^{sum s_i}` for `M >= 2, s_i >= 1`, Part (3) `L_0 = K <= 2^D`, `L_b = K(L_{b-1} + 1) <= 2K L_{b-1} <= 2^{D(b+1)}`, `1 + L_b <= 2 L_b <= 2^{D(b+2)}`, so `(2 A_b)^n <= 2^{n * 2^{D(b+2)}}`. Sound.
- **Section 3, Lemma 3 (`PROOF.md:76–112`):** `M = 2` if `b = 0`, `2 A_{b-1}` if `b >= 1`; `M >= 2` and `M^K = A_b`.
  - Case 1 (`r_0 in V` or `r_0 < l`): `Var(r) <= Var(l)` and `l not in V` forces `x < l`; hence `r_0\sigma <= a_i`, `w(r_0\sigma) <= S`, `w(r_0\sigma) + 1 <= S + 1 <= M^{|r_0|}(S + 1)`.
  - Case 2 (`root(r_0) in C`, `r_0 not < l`): `j = 0` gives `2 <= M(S+1)`; `j >= 1` uses `2 - j <= 1` and `(S+1) M^{|r_0|-1} >= 1` to get `<= 2(S+1)M^{|r_0|-1} <= M^{|r_0|}(S+1)`.
  - Case 3 (`root(r_0) in D`, `r_0 not < l`): Lemma 1(2) forces `b >= 1` and `A_{b(r_0\sigma)} <= A_{b-1}`; `j = 0` gives `A_{b-1} + 1 <= 2 A_{b-1} = M <= M(S+1)`; `j >= 1` uses `1 - j <= 0` and `A_{b-1}(S+1)M^{|r_0|-1} >= 1` to get `<= 2 A_{b-1}(S+1)M^{|r_0|-1} = M^{|r_0|}(S+1)`.
  - Case `r_0 = l` ruled out by termination of `R`. Sound (no left-linearity, constructor, or groundness assumptions needed).
- **Proposition 4 (`PROOF.md:114–127`):** Base step uses `|r| <= K` and `M^K = A_{b(s)}`, giving `w(t) + 1 <= w(s)`. Inductive step uses `w(s'_i) < w(s_i)` and (for `h in D`) Lemma 1(1) `b(t) <= b(s)`. Sound.
- **Lemma 5 & Main Theorem (`PROOF.md:131–145`):** Induction with `N = 2 A_m >= 4` gives `w(s) + 1 <= (2 A_m)^{|s|}`. For `|s| <= n`, every defined subterm has `|u| <= n`, hence `b(u) <= f(n)`, so `w(s) < w(s) + 1 <= (2 A_{f(n)})^n <= 2^{n * 2^{D(f(n)+2)}}`. Derivation length `l <= w(s) - 1 < w(s)` yields `dc_R(n) <= 2^{n * 2^{D(f(n)+2)}}`. Note that `n = 0` holds vacuously (no term has `|s| <= 0`), and `f(n)` handles `n >= 1` cleanly. Sound.
- **Scope Notes (`PROOF.md:145–150`):** Corollary `t:af` properly kept as a remark with explicit well-founded/finitely-branching caveats; no overclaiming on usable rules or dependency graphs.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_moser09.py`, zero floats, written independently before reading `verify.py`):**
  ```
  LEMMA2_BOUND_OK K=1..14 b=0..6 n=0..6 (exact L_b + small exact A_b)
  TRS_OK R_de K=4 D=3 dp=2 nodes=18 edges=19
  TRS_OK NLL_OMIT_DP K=2 D=2 dp=2 nodes=17 edges=21
  TRS_OK B0_DEFINED_SUBTERM K=5 D=4 dp=0 nodes=8 edges=7
  TRS_OK DEEP_DUP_COLLAPSE K=5 D=4 dp=3 nodes=512 edges=1980
  TRS_OK K1_UNARY K=1 D=1 dp=0 nodes=4 edges=3
  TRS_OK NON_CONSTR K=6 D=4 dp=2 nodes=29 edges=42
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/moser-0904.0570-dp-double-exp/verify.py`):**
  ```
  lines=485 imports=['itertools', 'random', 'typing'] floats=0 divs=0 fdivs=0
  LEMMA2_OK sum_cases=600 exp_cases=504
  ADVERSARIAL_TRS_OK trs=8 nodes=1970 edges=8561 rsde_exact=(1,4,18)
  RANDOM_FUZZ_OK trs=250 nodes=1312 edges=772
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Check `lipics.rta.2015.23` (returned 404 on Crossref per `TARGET.md`) and `S2`/post-2011 derivational-complexity DP papers for any prior improvement from triple to double exponential (e.g., `watch-1` per `#777`).
