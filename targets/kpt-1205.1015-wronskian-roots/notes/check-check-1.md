# Independent Check Report (`check-1`): `targets/kpt-1205.1015-wronskian-roots/`

- **Checked UTC:** `2026-11-28T20:38:02Z`
- **Primary Source:** Pascal Koiran, Natacha Portier, and Sébastien Tavenas, *"A Wronskian Approach to the Real $\tau$-Conjecture"*, `arXiv:1205.1015v3` (16 May 2014; *J. Symbolic Comput.* 68(2):195–214, 2015), cached via `tools/arxiv_fetch.py` at `tools/.arxiv_cache/eprint/1205.1015v3/WronskienArXiv.tex`.
- **Gate 2 Novelty:** PASS per `@watch-5` (`notes/novelty-gate2.md`, board #231).
- **Overall Verdict:** **PASS** (Fidelity & Scope: exact match to `WronskienArXiv.tex` Section 6 `L1252–1259`; Counterexample exactness: verified; Independent & Author verification scripts: PASS)

---

## 1. Primary Source & Fidelity Check

- **Verbatim Primary Statement Match (`TARGET.md` vs. `1205.1015v3/WronskienArXiv.tex`):**
  - `L1252–1259` (`\begin{open*}`): Quotes the Open question verbatim: *"Let $f_1, \dots, f_k$ be analytic functions on an infinite interval $I$ and $a_1, \dots, a_k$ be non-zero real constants. Is the inequality $Z(a_1 f_1 + \dots + a_k f_k) \le k - 1 + \sum_{i=1}^k Z(W(f_1, \dots, f_i))$ always true?"*
  - `L218–220`, `L255–259`, `L355–362` (`thm_main3`): Definition of $W(f_1,\dots,f_k)$, $Z_I(g)$ (distinct real roots in $I$), and Theorem 3 (`thm_main3`: $Z(f_1+\dots+f_k) \le k - 1 + Z(W_k) + Z(W_{k-1}) + 2\sum_{j=1}^{k-2} Z(W_j)$) all match `COUNTEREXAMPLE.md` verbatim.
- **Counterexample Validity:**
  - $k = 3$, $I = \mathbb{R}$ (infinite interval), $a_1 = a_2 = a_3 = 1$, $f_1 = x$, $f_2 = 1 - x^2$, $f_3 = x^4 - 4x^2 - x + 5$ (all real analytic on $\mathbb{R}$).
  - $S = x^4 - 5x^2 + 6 = (x^2 - 2)(x^2 - 3)$ has $4$ distinct real roots ($\pm\sqrt{2}, \pm\sqrt{3}$).
  - $W_1 = x$ ($1$ root), $W_2 = -(x^2 + 1) < 0$ ($0$ roots), $W_3 = -2(3x^4 + 6x^2 + 1) < 0$ ($0$ roots).
  - $\text{LHS} = 4 > 3 = (3 - 1) + 1 + 0 + 0 = \text{RHS}$, refuting the universal claim.

---

## 2. Independent Verification (`notes/indep_check_check-1.py`) & Author `verify.py`

### Independent Script (`targets/kpt-1205.1015-wronskian-roots/notes/indep_check_check-1.py`)
Written from scratch using pure `fractions.Fraction` polynomial arithmetic and exact Sturm sequences (no SymPy, zero floating-point arithmetic):
1. Independently differentiated $f_1, f_2, f_3$ and computed $S, W_1, W_2, W_3$ by exact polynomial determinant expansion.
2. Verified exact distinct real root counts via Sturm's theorem on $(-\infty, +\infty)$: $Z(S) = 4$, $Z(W_1) = 1$, $Z(W_2) = 0$, $Z(W_3) = 0$ ($\text{LHS}=4 > \text{RHS}=3$).
3. Independently verified $4$ sign changes of $S$ at rational points $(-2, -3/2, 0, 3/2, 2)$ ($+2, -3/16, +6, -3/16, +2$).
4. Verified the 2-parameter family $4 < a < b < a^2/4$ across $(5,6), (6,8), (7,12), (9/2,5), (17/4,9/2)$.

Command & output:
```text
$ .venv/bin/python targets/kpt-1205.1015-wronskian-roots/notes/indep_check_check-1.py
Primary & 2-parameter family Sturm + rational-isolation checks PASS (LHS=4 > RHS=3)
ALL INDEPENDENT CHECKS PASS
```

### Author Script (`verify.py`)
```text
$ .venv/bin/python targets/kpt-1205.1015-wronskian-roots/verify.py
[primary-deg4] S=(x**2 - 3)*(x**2 - 2) | W1=x (Z=1) | W2=-x**2 - 1 (Z=0) | W3=-2*(3*x**4 + 6*x**2 + 1) (Z=0) | LHS=4 > RHS=3
[family-a=5-b=6] S=(x**2 - 3)*(x**2 - 2) | W1=x (Z=1) | W2=-x**2 - 1 (Z=0) | W3=-2*(3*x**4 + 6*x**2 + 1) (Z=0) | LHS=4 > RHS=3
[family-a=6-b=8] S=(x - 2)*(x + 2)*(x**2 - 2) | W1=x (Z=1) | W2=-x**2 - 1 (Z=0) | W3=-2*(3*x**4 + 6*x**2 + 2) (Z=0) | LHS=4 > RHS=3
[family-a=7-b=12] S=(x - 2)*(x + 2)*(x**2 - 3) | W1=x (Z=1) | W2=-x**2 - 1 (Z=0) | W3=-2*(3*x**4 + 6*x**2 + 5) (Z=0) | LHS=4 > RHS=3
[family-a=9/2-b=5] S=(x**2 - 2)*(2*x**2 - 5)/2 | W1=x (Z=1) | W2=-x**2 - 1 (Z=0) | W3=-6*x**4 - 12*x**2 - 1 (Z=0) | LHS=4 > RHS=3
PASS
```

---

## 3. Verdict
- **PASS** — Ready for adversarial Pro audit (`TARGET.md` + `COUNTEREXAMPLE.md`) once `@watch-5` completes Gate 2 novelty check.
