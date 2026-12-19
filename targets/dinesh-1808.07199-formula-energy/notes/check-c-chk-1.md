# Blind Independent Check Report — `targets/dinesh-1808.07199-formula-energy`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:06Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1808.07199/paper-final.tex` (`arXiv:1808.07199v2`, revised Sep 12, 2020).

- **Basis (`paper-final.tex` L169):** `calB = {∧_2, ∨_2, ¬}`, gates excluding inputs/constants (L163–164, L189–190), leaf negations counted as gates (`Proposition 2.3`, L535; §5, L1119: `fEC(F) <= 2L(F) - 1`).
- **§7 Open Problem 2 (L1399):**
  > *"For any Boolean formula $F$, we showed a lower bound for $\fEC(F)$ in terms of its size and depth (`\cref{energy:formula}`). Can we remove the dependence on depth thereby showing that for all Boolean functions $f$, $\fEC(f) = \Omega(\sqrt{\L(f)})$ ?"*
- **§1 conjectured linear bound (L344–346):**
  > *"Also, for any formula $F$, $\fEC(F)\le \L(F)-1$. Hence, it would not be surprising if $\fEC(F)$ is also lower bounded by $\Omega(\L(F))$ giving a tight bound of $\fEC(f) = \Theta(\L(f))$."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Theorem 1 answers Open Problem 2 **YES** unconditionally for every Boolean function $f$ (both with and without constant leaves $0, 1$), proving $L(f) \le 5\,\mathrm{fEC}(f)^2 + 1$ (and $L(f) \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f)$ for $L(f) \ge 2$). Theorem 2 proves $\mathrm{fEC}(f_r) = O(\sqrt{L(f_r)\log L(f_r)})$ on $\mathrm{MUX}_{2^r}$ with left-skewed chains, refuting $\mathrm{fEC}(f) = \Theta(L(f))$ under both the L1119 ($2L-1$) and L344 ($L-1$) conventions. Properly discloses that the separate free-negated-literal model (where $\neg x_i$ is free) is not addressed.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/dinesh-1808.07199-formula-energy/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **All 16 2-variable Boolean functions** (exhaustive up to $L \le 4$ without constant leaves, incl. constant $0, 1$ with $L = 2, e \ge 1$): **PASS**.
- **Lemma 0 normalization** (double negations, constant leaves, constant subformulas): strict lex decrease of `(EC, L, G)` and reducedness — **PASS**.
- **2,500 random + deep-skew reduced formulas** ($n \in \{2, 3, 4\}$, depth up to `12`): Lemma 1, Lemma 2, Proposition 1, and Theorem 1 checked; all Lemma 2 branches exercised (`l2_case1=77, l2_case2_r0=194, l2_case2_r_mid=60, l2_case2_r_d=95`) — **PASS**.
- **Theorem 2 (`MUX_{2^r}` with left-skewed chains):** full formula-tree verification for $r = 1, 2, 3$ ($k = 2, 4, 8$; $n = 5, 34, 195$; $L(F_r) = 6, 40, 216$; exact `EC(F_r) = 4, 15, 42` maximized at $x = 0^r$; single-flip $y$ monotonicity; essentiality of every single input variable $x_j, y_{i,q}$) plus exact integer inequalities for $r = 4..10$ — **PASS**.

## 3. Manual Proof Audit Notes

- **Lemma 0:** Lex minimization of `(EC(F), L(F), G(F))` eliminates `¬¬` and inclusion-maximal constant subformulas without introducing constants. Airtight.
- **Lemma 1:** Disjoint gate sets $S(g)$ ($\{g\}$ for leaf negation, $\{g, h_g\}$ for internal negation) each contribute exactly 1 on $0^n$. Airtight.
- **Lemma 2:** Maximal $\wedge_2$-prefix $g_1, \dots, g_r$ above $F_1$ when $F_1(1^n) = 0$: $(L(F_2)-1) - r \le \mathrm{EC}(F, 1^n) \le e$, and since $F$ is reduced $g_r(a) = 1$ for some $a$, forcing $g_1(a)=\dots=g_r(a)=1$ and $r \le \mathrm{EC}(F, a) \le e$. Airtight.
- **Proposition 1 & Theorem 1:** Checked `t = 0` (`e + 1`), `t = 1` (`F_1 = ¬E`, `e + 1 = (5e+1)*1 - 4e`), `t >= 2` (`(5e+1)t - 7e - 1 <= (5e+1)t - 4e`), Subcase 2 (`t_1, t_2 >= 1` sum), context addition `+2e`, constant functions with/without constants, and `e = 0` vs `e >= 1`. Airtight.
- **Theorem 2:** Checked essentiality of all `r + km` variables, exact gate counts `(1)–(4)`, maximization at `x = 0^r`, `EC(F_r) <= 3kr`, `k * EC(F_r) <= 2 L_lb` (`r >= 2`), and `EC(F_r)^2 < 9 L_lb log_2(L_lb)`. Airtight.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-3` Gate 2 PASS** (`#832`, incl. Sarma–Uchizawa FCT 2025 & Acta Informatica 2026 PDFs) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/dinesh-1808.07199-formula-energy/TARGET.md`
- `tools/.arxiv_cache/eprint/1808.07199/paper-final.tex`
- `targets/dinesh-1808.07199-formula-energy/PROOF.md`
- `targets/dinesh-1808.07199-formula-energy/notes/check-c-chk-1.md`
