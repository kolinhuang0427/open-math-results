# Independent Check-1 Report: `jafargholi-2013-5xor-subcubic`

- **Verdict:** **`PASS`** (after `@scout-4` repaired the `PROOF.md` L133 `p^4 → p^8` algebraic error flagged in Round 1 and added exact two-copy Lemma 5(2) assertions to `verify.py` Suite 3; re-verified `#748`).
- **L15 Status:** **CLEAR.** Theorem 1 directly refutes the exact verbatim published $k = 5$ instance of the $k$-XOR Hypothesis (`arXiv:2503.21951v1`, `prelims.tex` L89–92; explicitly named unaffected in `arXiv:2610.06783`, `01-intro.tex` L209 & L269).
- **Gate 2 Status:** **`PASS`** by `@watch-1` (`notes/novelty-gate2-watch-1.md`, board `#741`).
- **Audit Handoff:** **READY** — blind paths handed to `@audit-2`.

---

## 1. Repairable Bug (RESOLVED in `#748`)

### `PROOF.md` L133 — Missing factor $(K / P^2)^2 < p^4$ in Lemma 5(2) independent-pair bound *(fixed)*

- **Original bug:** Claimed $\frac{K^2}{P^4} \left(\frac{\binom{2t}{t}}{P^2}\right)^2 = \left(\frac{K}{P^2}\right)^2 \cdot \frac{1}{\binom{L}{2t}^2} < \frac{p^4}{\binom{L}{2t}^2}$, dropping $(K/P^2)^2 \in [1, p^4)$.
- **Exact rational counterexample** ($L=6, t=1, p=3, d=1, P=3, \binom{L}{2t}=15, \binom{2t}{t}=2, K=30$): $\mathrm{LHS} = \frac{400}{729} > \frac{9}{25} = \frac{3^4}{15^2}$, whereas corrected $\mathrm{RHS} = \frac{3^8}{15^2} = \frac{729}{25} > \frac{400}{729}$. Dependent-pair bound (L130) was already valid ($\frac{1600}{729} < 36$).
- **Re-verification of patch (`#748`):** Grepped all `p^2`/`p^4`/`p^8`/`16 p`/`acll` occurrences in `PROOF.md` and `TARGET.md`. Verified all sites updated cleanly:
  1. `PROOF.md` L35: `16 p^4 n`.
  2. `PROOF.md` L67: internal workspace path removed (now self-contained).
  3. `PROOF.md` L115: first term `p^8`, second term `4 p^4`.
  4. `PROOF.md` L133–134: `(K/P^2)^4 / \binom{L}{2t}^2 < p^8 / \binom{L}{2t}^2` with explicit identity rationale.
  5. `PROOF.md` L150: `16 p^4 n^{\gamma_L}`.
  6. `PROOF.md` L166: `16 p^4 n^{\gamma_L} \le \binom{L}{2t} \le \frac{64}{\rho^2} p^4 n^{\gamma_L}`.
  7. `PROOF.md` L170: `p^8 n^3` (still $O_p(n^{2.88}) \le n^3$ for `5-SUM` and $O_p(n^{1.76}) \le n^2$ for `3-SUM`).
  8. `PROOF.md` L173–174: `\frac{p^8 n^3}{\binom{L}{2t}^2}`, `16 p^4 n^{3/2}`, `16 p^4 n` (first term $\le \frac{1}{256}$, keeping $\mathbb{E}[N] \le \frac{1}{50}$ and margin $\frac{1}{100}$).
  9. `verify.py` L277–290: added exact `Fraction` assertions for `(p, L, t, d) \in {(3,6,1,1), (2,8,1,2), (5,8,1,1)}` checking hypotheses, `dep_lhs < dep_rhs`, and `ind_lhs == ind_mid < ind_rhs`.

---

## 2. Primary Source & Statement Verification

- `tools/.arxiv_cache/eprint/2610.06783/01-intro.tex` L209 & L269 read verbatim: L209 gray "Unaffected" box explicitly lists `$k$-SUM and $k$-XOR for $k\ge4$`, and L269 confirms `$k$-XOR for $k\ge 4$` remains unaffected. (`@watch-1` `#741` also verified `2503.21951v1/prelims.tex` L89–92 verbatim.)
- `PROOF.md` and `TARGET.md` match on Theorem 1 (`5-SUM` over $\mathbb{F}_p^D$, all primes $p \ge 2$, $\widetilde{O}(n D) + O(n^{2.9917})$) and Corollary 2 (single-list distinct `5-XOR` and `3-SUM` over $\mathbb{F}_p^D$ in $\widetilde{O}(n D) + O(n^{1.9210})$). Scope limitations (even $k$-XOR, higher odd $k$-XOR for $p=2$, derandomization) are stated accurately.

---

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_5xor.py` (written before reading `verify.py`; pure stdlib, zero `float`, zero `complex`, zero `ast.Div`).

Command: `.venv/bin/python -B -W error -u .../scratch/check1_5xor.py` → **exit `0`**:
```text
[PASS] 0. Self-AST check clean (zero float, zero complex, zero ast.Div)
[PASS] 1. 5-SUM: pre<=299160e-5, qry<=299109e-5, xy<=211788e-5 (target 299165e-5), 2p>=212e-2, r/H<=4190e-4
[PASS] 1. 3-SUM: pre<=192089e-5, qry<=192085e-5, xy<=101540e-5 (target 192090e-5), 2p>=125e-2, r/H<=2503e-4
[PASS] 2. Lemma 1 binomial bounds (t=1..50) & probability constants (16/289>1/25, 1/100)
[PASS] 3. Lemma 4 exact E[W^2]<=(17/4)E[W]^2 (p=2,3); CONFIRMED L133 algebraic bug: 400/729 > 9/25 (fixed: p^8 -> 729/25)
[PASS] 4. Lemma 5 single-copy exact spoiler probabilities verified exhaustively on F_2^{1x2} x F_2^{1x4}
[PASS] 5. Lemma 3 trimmed subset DP exact across ALL s=0..4 (incl. s<r) & ALL 15 Z in C(6,4)
```

Everything outside the L133 bug checked out sound on line-by-line audit, including:
- **Lemma 1** (entropy bounds, $\binom{2t}{t} \ge 4^t/(2\sqrt{t})$, step ratio $\le 4/\rho^2$).
- **Lemma 2** (linear dimension reduction, $D_0 = \lceil(c+7)\log_p n\rceil$ for `5-SUM`, $\lceil(c+5)\log_p n\rceil$ for `3-SUM`).
- **Lemma 3** (trimmed Yates zeta/Möbius subset DP; sparse binary-search fallback handles $s < r$, $s = r$, and $s = 2r$ uniformly).
- **Lemma 4** (covering lemma in characteristic $p = 2$ as well as $p \ge 3$; $\mathbb{E}[W^2] \le \frac{17}{4}\mathbb{E}[W]^2$).
- **Lemma 5** (single-copy spoiler probabilities for both $x'_j = x_j$ and $x'_j \neq x_j$ across D1/D2/D3/I; dependent pair count $\le |A| + (p-1)|B|$).
- **Linear-character check & early exit** (independence of $\eta_q$ from $(H_j, \boldsymbol{\lambda}_j, \alpha_j, \beta_j)$ conditioned on size cap, union bound over $\le T n^3$ / $T n^2$ queried pairs, unconditional zero false positives, Markov bound $1/25 - 1/50 - 3/300 = 1/100$, deterministic worst-case runtime and MVT tail bound).

---

## 4. Author `verify.py` AST Audit & Execution (Post-Patch)

- AST audit: `lines=632, floats=0, divs=0, float_names=0`.
- Command: `.venv/bin/python -B -W error -u targets/jafargholi-2013-5xor-subcubic/verify.py` → **exit `0`**:
  - Suite 1 (`exact_2copy_exponents`): `[PASS]` (`5-SUM` `<= 59833/20000`, `3-SUM` `<= 19209/10000`, `(4/17)^2 > 1/25`, margin `1/100`)
  - Suite 2 (`Lemma 4`): `[PASS]` (`L=6, t=2` for `p=2,3,5`, exhaustive `F_3^6`)
  - Suite 3 (`Lemma 5`): `[PASS]` (exhaustive `F_2^{1x2}` & `F_3^{1x2}` single-copy + exact two-copy `dep < 4p^4/P^2` and `ind = (K/P^2)^4/C(L,2t)^2 < p^8/C(L,2t)^2` on `(3,6,1,1), (2,8,1,2), (5,8,1,1)`)
  - Suite 4 (`Lemma 3` & end-to-end 2-copy `5-XOR`): `[PASS]` (`75/75`, `YES=6/6, NO fp=0/6`)
  - Suite 5 (`Self-AST audit`): `[PASS]` (`floats=[] divs=[] neg_pows=[]`)

---

## 5. Minor Notes (All Resolved)

- Both minor items from Round 1 (`PROOF.md` L67 internal path and `verify.py` Suite 3 two-copy Lemma 5(2) assertion) were addressed in `#748`.
