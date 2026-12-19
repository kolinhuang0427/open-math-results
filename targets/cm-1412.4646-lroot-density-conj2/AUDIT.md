# Blind Audit Report: `cm-1412.4646-lroot-density-conj2`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1412.4646v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1412.4646v3` (`runs_Lroots_arxiv.tex`, Maxime Crochemore and Robert Mercaş, *"On the density of Lyndon roots in factors"*, *Theoretical Computer Science* **656**, Part B (2016), pp. 234–240, `DOI:10.1016/j.tcs.2016.02.015`):

1. **Exact Definitions (`runs_Lroots_arxiv.tex` L149–154, L463–466, Figure `figu-LW` L520–552):**
   - **Run:** maximal periodic interval $[l \dd r]$ with smallest period $p \le (r - l + 1)/2$ that cannot be extended left or right without increasing the smallest period.
   - **$\mathrm{Lroot}$:** interval $[a \dd a + p - 1] \subseteq [l \dd r]$ of the **first (leftmost)** occurrence of a Lyndon word of length $p$ under the single fixed alphabet ordering $<$ (`a < b`, i.e., `0 < 1`); explicitly cross-checked against Figure `figu-LW` (`ababaababbababb`, interval `[4..9]`, $6$ $\mathrm{Lroot}$s including length-$1$ roots `a` and `b`).
2. **Exact Conjecture (`runs_Lroots_arxiv.tex` L838–843 & informal claim L562–564):**
   - *"For a given word, any interval of length $\ell > 0$ of positions on the word contains at most $\ell$ $\mathrm{Lroot}$s, and the maximum number is obtained only when the factor corresponding to the interval is of the form $a(ab)^{\frac{\ell-2}{2}}b$, where $\ell > 3$, and the letters $a$ and $b$ satisfy $a < b$."*
3. **Exact Refutation & Scope Honesty:**
   - The 23-letter binary word $w = \texttt{01011010010110101101011}$ (`ababbabaababbababbababb`) over $0 < 1$ has interval $[7 \dd 14]$ of length $\ell = 8 > 3$ spelling $w[7 \dd 14] = \texttt{00101101}$ (`aababbab`), which contains **exactly $8$** distinct run $\mathrm{Lroot}$s yet is **not** of the form $c(cd)^3 d$ for any letters $c, d$ (every such word ends in $dd$, whereas `00101101` ends in `01`).
   - `TARGET.md` L36 and `PROOF.md` L123–124 honestly disclose that Conjecture 1 (`\label{pr:rep}`, L469–473: every interval of length $\ell$ contains $\le \ell$ run $\mathrm{Lroot}$s) remains open, and do not claim global minimality of $\ell = 8$.

---

## 2. Hand Character-by-Character Audit

Verified all $8$ runs $R_1, \dots, R_8$ in $w = \texttt{0101101\,00101101\,01101011}$ (`len = 23`, indices `0..22`) directly by hand:
- $R_1 = [7 \dd 8]$ ($p = 1$, `00`): $w[6] = 1 \neq 0$, $w[9] = 1 \neq 0$, $\mathrm{Lroot} = [7 \dd 7]$ (`0`).
- $R_2 = [11 \dd 12]$ ($p = 1$, `11`): $w[10] = 0 \neq 1$, $w[13] = 0 \neq 1$, $\mathrm{Lroot} = [11 \dd 11]$ (`1`).
- $R_3 = [8 \dd 11]$ ($p = 2$, `0101`): $w[7] = 0 \neq 1 = w[9]$, $w[12] = 1 \neq 0 = w[10]$, $\mathrm{Lroot} = [8 \dd 9]$ (`01`).
- $R_4 = [12 \dd 16]$ ($p = 2$, `10101`): $w[11] = 1 \neq 0 = w[13]$, $w[17] = 1 \neq 0 = w[15]$, leftmost `01` at $\mathrm{Lroot} = [13 \dd 14]$.
- $R_5 = [5 \dd 10]$ ($p = 3$, `010010`): $w[4] = 1 \neq 0 = w[7]$, $w[11] = 1 \neq 0 = w[8]$, leftmost `001` at $\mathrm{Lroot} = [7 \dd 9]$.
- $R_6 = [9 \dd 14]$ ($p = 3$, `101101`): $w[8] = 0 \neq 1 = w[11]$, $w[15] = 0 \neq 1 = w[12]$, leftmost `011` at $\mathrm{Lroot} = [10 \dd 12]$.
- $R_7 = [8 \dd 22]$ ($p = 5$, `(01011)^3`): $w[7] = 0 \neq 1 = w[12]$, $r = 22 = n - 1$, leftmost Lyndon rotation `01011` at $\mathrm{Lroot} = [8 \dd 12]$.
- $R_8 = [0 \dd 15]$ ($p = 8$, `(01011010)^2`): $l = 0$, $w[16] = 1 \neq 0 = w[8]$, primitive (`0101 != 1010`), unique Lyndon rotation `00101101` occurs first at $\mathrm{Lroot} = [7 \dd 14]$.

All $8$ runs are primitive, left/right maximal, pairwise distinct, and have $\mathrm{Lroot} \subseteq [7 \dd 14]$; $w[7 \dd 14] = \texttt{00101101}$ is Lyndon and not of the form $c(cd)^3 d$ for any $c, d$. Zero flaws and zero typos in `PROOF.md`.

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_cm1412.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- Independently reproduced Figure `figu-LW` ($k = 2$, length $6$) and Proposition `prop:lower` ($k = 3$, length $8$, `00101011`) from `runs_Lroots_arxiv.tex`.
- Exhaustively enumerated all runs and $\mathrm{Lroot}$s of $w$ from the literal primary-source definition, confirming **exact** match to the $8$ runs $R_1, \dots, R_8$ inside $[7 \dd 14]$ (and zero additional $\mathrm{Lroot}$s in $[7 \dd 14]$, zero Conjecture-1 violations anywhere in $w$).
- Exhaustively checked all $\sum_{n=1}^{12} 2^n = 8{,}190$ binary words of length $\le 12$: zero Conjecture-1 violations and zero non-canonical equalities for $\ell \ge 4$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/cm-1412.4646-lroot-density-conj2/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`). *(Harmless cosmetic docstring note in `verify.py` L12: mentions `length <= 14` whereas Part 6 at L150 and `PROOF.md` L124 accurately check `length <= 12`.)*

---

## 5. Verdict

**Verdict: PASS.** Concrete, elementary, completely hand-verifiable and independently exact-computed counterexample unconditionally refuting Conjecture 2 (`runs_Lroots_arxiv.tex` L838–843 and informal claim L562–564) of Crochemore and Mercaş (`arXiv:1412.4646v3` / *TCS* 2016).
