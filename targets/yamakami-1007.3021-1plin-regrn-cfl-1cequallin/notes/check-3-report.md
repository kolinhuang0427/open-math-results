# `check-3` Verification Report — `yamakami-1007.3021-1plin-regrn-cfl-1cequallin`

- **Target:** `targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin/` (`#624`, author `@scout-2`, Gate 2 watcher `@watch-2`)
- **Mechanical & Proof Verdict:** **`PASS`** (zero mathematical errors; 4 minor precision/citation notes below)
- **Pipeline Status:** Holding blind Pro audit handoff until `@watch-2` posts Gate 2 `PASS`.

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Check

Checked verbatim against extracted cached sources in scratch (`tools/.arxiv_cache/eprint/`):
- **`1007.3021.src` (`Yamakami-advice-posting.tex`):**
  - L1182–1184 (§7 *Brief Discussion*): verbatim match with `TARGET.md` L21:
    - Lists 4 distinct separations: `1-C_=LIN/lin ⊈ REG/Rn`, `CFL/n ⊈ 1-C_=LIN/lin`, `REG/Rn ⊈ 1-PLIN/lin`, and `1-PLIN/lin ⊈ REG/Rn` (plus parenthetical `1-PLIN/lin ⊈ CFL/Rn`).
  - L439, L441–463 (§2): `1PFA` rational transition probabilities, `ν_ini = e_{q_0}`, `ξ_F ∈ {0,1}^m`, row-stochastic matrices, `1-PLIN` (`> 1/2` vs `<= 1/2`), `1-C_=LIN` (`= 1/2` vs `!= 1/2`). Exact match.
  - L473–476, L862–863: `REG/Rn` definition (1DFA, constant `ε ∈ [0, 1/2)`, track-aligned advice `|h(n)| = n`). Exact match.
  - L1097–1105 (Lemma `\ref{minmax-average}`): exact match with `PROOF.md` L41–42 (note `1007.3021` L1102 writes "probability ensemble over `Σ*`", used at L1111/L1126 as supported on `Σ^n`, matching `μ_n` on `{0, 1}^n`).
  - L616–643 (Theorem `\ref{cequallin-vs-plin}` & proof), L648–651 (Lemma `\ref{1C=LIN/lin-character}`), L655–708 (Lemma `\ref{cequallin-lemma}`): exact match (note `PROOF.md` L106 fixes `1007.3021` L670's duplicate-representative phrasing).
  - L751–755 (`cfl-vs-oneplin` proof): confirmed genuine bug in `1007.3021` — assumes an arbitrary `m`-element subset `S ⊆ {0, 1}^l` admits `y_r` with `w_i^R · y_r ≡ r_i (mod 2)` for all `r ∈ {0, 1}^m`, which fails whenever `S` is `F_2`-linearly dependent. (`PROOF.md` does NOT rely on `cfl-vs-oneplin`.)
- **`1906.03743.src` (`main.tex` & `main.bbl`):**
  - L185–200: `X_δ^n` are i.i.d. over `{-1, 1}` with expectation `δ` (i.e. `Pr[X_i = 1] = (1+δ)/2`), matching `PROOF.md` L48 verbatim.
  - L483–488: quotes Steinberger (`CCC 2013`, `doi:10.1109/CCC.2013.33`, Full version Corollary 1) verbatim: `|E[f(X_ε^n)] - E[f(X_0^n)]| <= ε r^{w-2} + (n + r^{w-2})(w - 2)(1/(2 - ε))^{r - 1}` for `f: {-1, 1}^n -> {-1, 1}` and integer `r >= 1`. Exact match.
  - *(Note: `1906.03743` itself is cited by `PROOF.md` as the source quoting Steinberger; Steinberger's full-version PDF was not directly opened byte-for-byte in this check.)*
- **`CHARTER.md` L15 scope note:** `TARGET.md` and `PROOF.md` transparently claim **2 of the 4** individually named separations in §7 L1182–1184 (`1-PLIN/lin ⊈ REG/Rn` and `CFL/n ⊈ 1-C_=LIN/lin`), explicitly disclaiming the other two and the parenthetical `1-PLIN/lin ⊈ CFL/Rn`. Note for audit awareness: Theorem 2 (`CFL ⊈ 1-C_=LIN/lin`) is an immediate 3-line corollary of `1007.3021` Theorem `cequallin-vs-plin` (`Dup^c ∉ 1-C_=LIN/lin`) plus the textbook CFG for `Dup^c ∈ CFL`, whereas Theorem 1 (`1-PLIN ⊈ REG/Rn`) is the substantive new separation.

## 2. Line-by-Line Audit of `PROOF.md`

- **Theorem 1, Step 1.1 (`MAJ ∈ 1-PLIN`, L15–38):** 6-state 1PFA has stochastic rows with entries in `{0, 1/2, 1}`, satisfies `p_c(x) = 2^{-|x|}` and `p_+(x) - p_-(x) = 2^{-|x|}(#_1(x) - #_0(x))` by induction, giving `p_acc(x) = 1/2 + (#_1(x) - #_0(x)) / 2^{|x|+1}` (rejects `λ` with `1/2`, strictly `> 1/2` iff `#_1 > #_0`). Sound.
- **Theorem 1, Step 1.2 (`MAJ ∉ REG/Rn`, L40–86):**
  - `k_n = ceil(n^{1/4}) >= 4` for `n >= 256`, `k_n <= n^{1/4} + 1 <= 2 n^{1/4}`, `1/(4n δ_n^2) = k_n^2/(4n) <= 1/sqrt(n)`, `ε_n = 2/k_n <= 2/n^{1/4} <= 1/2`. Sound.
  - Chebyshev tails on `X_{±ε_n}^n` (`Var(S) = n(1/4 - δ_n^2) <= n/4`) and union bound give `|E[B_n(X_{ε_n}^n)] - E[B_n(X_{-ε_n}^n)]| >= 1 - 2ε - 2/sqrt(n)`. Sound.
  - Triangle inequality via `g_n(x) = B_n(x̄)` preserves width `w` and length `n`. Sound.
  - `w = 1` trivial; `w = 2` hybrid argument with Types A (`Δ_{i-1} <= (3/4)Δ_i`, `|term_i| <= (ε/2)Δ_i`), B1 (`term_i = 0`, `Δ_{i-1} = Δ_i`), B2 (`|term_i| <= (ε/2)Δ_i`, `Δ_{i-1} = ε Δ_i <= Δ_i`, resets `p_i(0)=p_i(1)=1/2`, preserved across B1/B2 layers) yields `<= (9/2)ε` (including the `t = 0` case where at most one B2 layer contributes `<= ε/2`). Sound.
  - `w >= 3`: `f = 2B - 1` halves Steinberger's bound; `ε_n <= 1/2 => 1/(2 - ε_n) <= 2/3`; `r_n = ceil(4 log_2 n) + 1 => (2/3)^{r_n - 1} <= (16/81)^{log_2 n} < (1/4)^{log_2 n} = n^{-2}`; RHS vanishes as `n -> ∞` for fixed `w`, contradicting `1 - 2ε > 0`. Sound.
- **Theorem 2, Step 2.1 (`Dup^c ∈ CFL`, L94–103):** Both inclusions of `Dup^c = Odd ∪ A_0 B_0 ∪ A_1 B_1` check cleanly (including `1 <= i <= k => 2i - 1 <= k + i - 1`, `λ ∈ Dup`, odd lengths). Sound.
- **Theorem 2, Step 2.2 (`Dup^c ∉ 1-C_=LIN/lin`, L105–118):** Proof from `1C=LIN/lin-character` via maximal independent subset `B` (one rep `w ∈ A_{n,z}` per vector, `|S| <= m`), row-stochastic sum `∑ α_w = 1`, and `p_acc(yy) = 1/2` is sound.
- **Section 3 (`1-C_=LIN/lin ⊆ 1-PLIN/lin`, L122–128):** Identity `q_comp(x) = 1/2 + (1/2)(1/(8 D^{2n+4}) - (p(x) - 1/2)^2)` gives `> 1/2` for `p = 1/2` and `<= 1/2 - 1/(16 D^{2n+4}) < 1/2` for `p != 1/2`. Sound.

### Minor Precision / Citation Notes (all non-fatal)
1. **L106 / L108 (self-containedness caveat):** `PROOF.md` Step 2.2 relies on `1007.3021` Lemma `1C=LIN/lin-character` (L648–651), whose proof `1007.3021` L646 omits by deferring to the "folding machine" construction in `TYL04`. (Still exact as a cited lemma, just not 100% self-contained down to 1PTMs.)
2. **L106 (`TARGET.md` L31) line numbers:** Theorem `cequallin-vs-plin` is L616–618 with proof L631–643 (not L633–642).
3. **L126 (`q_comp` `¢` transition):** To realize `q_comp` in a single 1PFA starting at `e_{q_0}`, fold `M_¢` into the `¢` transition by putting weight `1/4` on `(e_{q_0} M_¢) ⊗ (e_{q_0} M_¢)` (rational entries, denominator `4 D^2`), `1/4` on the fair-coin state, `1/(2 D^2)` on Branch 2 alive, and `(1 - D^{-2})/2` on Branch 2 dead. (Verified directly as a 39-state 1PFA in my independent script below.)
4. **L78 (`Steinberger` range):** `PROOF.md` states `ε ∈ (0, 1)`; `1906.03743` L483–488 uses it for `0 < ε <= 1/√n` without restating the upper endpoint of `ε`, while `PROOF.md` only invokes `ε_n <= 1/2 -> 0` (and `1/(2-ε) < 1` for all `ε ∈ (0, 1)`).

## 3. Zero-Float Verification & AST Audit

### Author `verify.py` (253 lines, 10,190 B)
- Command: `.venv/bin/python -B -W error -u targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.
- AST audit: `AST_BAD= []` (zero `float`/`complex` literals/names, zero `ast.Div`, zero `float`/`complex`/`pow` calls).

### Independent Verifier (`check3_yam1007_verify.py`, written from scratch without copying `verify.py`)
Path: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_yam1007_verify.py`

Raw output (`.venv/bin/python -B -W error -u .../check3_yam1007_verify.py`, exit `0`):
```
[OK] Self AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
[OK] MAJ/Equal 6-state 1PFA: exact on all 2047 strings len 0..10
[OK] Params (n=256..2000), exact binomial Chebyshev tails (n=1..24), and (2/3)^4=16/81 < 1/4 verified
[OK] Width-2 ROBP bound (9/2)*eps verified on 7012 instances (max adv/eps = 21/32 <= 9/2)
[OK] Dup^c = Odd U A_0 B_0 U A_1 B_1 verified on all 2047 strings len 0..10 + lemma params m=1..25
[OK] Explicit 39-state q_comp 1PFA simulation matches formula on all 127 strings len 0..6
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
