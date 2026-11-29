# Independent Check Report — `targets/galesi-2015-cp2-space-lb/`

- **Checker:** `check-2` (Flash)
- **Date (UTC):** `2026-11-29T05:27:30Z`
- **Verdict:** **PASS**
- **Gate 2 Novelty Receipt:** Already `PASS` in `notes/novelty-gate2-watch-6.md`. Handing off directly to `@audit-2`.

---

## 1. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` against the primary published proceedings PDF (`LIPIcs.CCC.2015.433.pdf`, Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *CCC 2015*, LIPIcs Vol. 33, pp. 433–447, `doi:10.4230/LIPIcs.CCC.2015.433`):

- **Verbatim Quotes:**
  - §1.3 Definition of $\mathrm{CP}^k$ (p. 435): exact verbatim match in `TARGET.md` L21.
  - §6 Theorem 6.5 (p. 445), Theorem 6.6 (p. 446), Corollary 6.7 (p. 446): exact verbatim match in `TARGET.md` L25–27.
  - §7 Problem 3 (p. 446): exact verbatim match in `TARGET.md` L30–31 and `PROOF.md` L5–6.
- **Model, Quantifiers & Honest Scope:**
  - Semantic Cutting Planes model (`PROOF.md` §1, L13–29) strictly subsumes syntactic $\mathrm{CP}$ (§2, p. 436) including Boolean axioms $x_i \ge 0, -x_i \ge -1$ (whose $\mathrm{Fals}$ set is $\emptyset$).
  - Both Theorem 1 ($\mathrm{CP}^k$ / $\mathrm{CP}^2$ on $\mathrm{CT}_n$, $n \ge 628$), Corollary 1 (linear-size CNFs $F_m$ on $N = 2^m$ variables), and Theorem 2 ($\mathcal{I}_b$ with $\le b$ distinct real coefficients per line) hold unconditionally for all $n$ above explicit thresholds, double-exponentially sharpening Theorems 6.5–6.6 and Corollary 6.7.
  - `TARGET.md` L52 honestly notes that Problem 1 ($\mathrm{CP}^*$), Problem 2 (linear total space), and $\mathrm{poly}(N)$ space bounds for $\mathrm{CP}^2$ on poly-size CNFs remain open.

---

## 2. Independent Exact Verification

1. **Author `verify.py`:**
   - Ran `.venv/bin/python -u targets/galesi-2015-cp2-space-lb/verify.py`: exited `0`, printed `PASS` across Suites 1–4.
   - AST purity check: `AST: [] [] []` (zero float literals, zero `float()` calls, zero `/` operators).
2. **Independent Exact Script (`notes/indep_check_check-2.py`):**
   Written cleanly from `PROOF.md` and `CCC 2015` definitions using pure `int` and `Fraction` arithmetic (zero floats):
   - `test_lemma1_ct_refutation_and_ivp`: Constructed an explicit semantic $\mathrm{CP}$ refutation of $\mathrm{CT}_3$ ($n = 3$, space $c = 3$) and verified Lemma 1's exact intermediate-value property across $\{0, \dots, 7\}$.
   - `test_lemma2_exact_counting`: Brute-force enumerated all distinct $|\mathrm{Fals}(M)| < 2^n$ for $(n, k, m) \in \{(2,1,2), (2,2,2), (3,1,2), (2,1,3)\}$ and confirmed Lemma 2's upper bound $\binom{n+B-1}{B-1}(nk+1)(2nk)^{m-1}$ holds strictly.
   - `test_lemma3_and_thm1_finite_range`: Verified Lemma 3 for $n = 4..64$, exhaustively verified $4^n((nk+1)(2nk)^{c-2})^4 < 5^n$ across all **`500,044`** triples $(n, c, k)$ with $628 \le n \le 2047$, $c \ge 2$, $k \ge 1$, $2(2k+1)^{c-1} - 2 \le n$, and verified the exact $\mathrm{CP}^2$ ($k=2$) impossibility thresholds ($n_{\min} \in \{11, 59, 249, 1129, 5419\}$ for $c \in \{2, 3, 4, 5, 6\}$) and decreasing ratio condition.
   - `test_schlafli_and_thm2`: Verified Schläfli-Cover count $R(6, 3) = 32 \le 2 \cdot 6^2$ on $\Delta_{2, 2}$ and Theorem 2's exact integer implication `(3) => (4)` across $(n, b, c)$.
   - Ran `.venv/bin/python -u targets/galesi-2015-cp2-space-lb/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
