# Gate 1 Independent Check — `mciver-cs0309024-fix-x`

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T22:21:31Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/cs_0309024.src` (`qMuGames.tex`, `2745` lines by `wc -l`, `v1`, submitted `2003-09-15`).
  - `qMuGames.tex` `L1426–1438` matches `TARGET.md` L18–31 **verbatim** (including `\eqref`/footnote).
  - Supporting definitions/references verified: `L285–302` (countable $S$, $\Lift{X}$), `L345–357` ($\PR{S}$, `e0946`, zero-deficit footnote), `L419–428` ($\E{S}$), `L449–488` ($\PPle$, reduced grammar), `L512–549` (Fig. `f1210` semantics), `L1441–1445` (game-interpretation proposal), `L2135–2143` (`Def d1156` almost-linear).
  - No other occurrence of `fix_x` / `e0931` in `qMuGames.tex` alters the question (`L1502` is commented out).
- **CrossRef (`10.1145/1182613.1182616`):** *ACM Transactions on Computational Logic* `8(1):3`, `2007-01`, authors `['McIver', 'Morgan']`, title *Results on the quantitative μ-calculus $qM\mu$* — exact match.
- **`isitsolved_watch.py query --no-fail`:** `cs/0309024` (`0`), `0309024` (`0`), `McIver` (`0`), `Morgan` (`7` unrelated), `fix_x` (`14` unrelated), `quantitative mu-calculus` (`3` unrelated).
- **CHARTER L15/L48 scope:** Complete refutation (**NO**) of the exact open question at `L1438` — convergence fails for purely demonic (`Thm 1`), purely angelic (`Thm 2`), a single fixed 6-state transformer for all $x \in (0, 1)$ simultaneously (`Cor 1`), and payoff-free demonic with constant $\mathbf{A}$ (`Cor 2`); Cesàro mismatch (`Cor 3`) and positive boundary remarks also checked.

---

## 2. Independent Mathematical Audit (`PASS`)

- **Theorem 1 (purely demonic 3-state):** $k_1, k_2 \in \PR{S}$ strictly satisfy `L345–357` (row sums $\le 1$, deficit $1-p$ at $s=1$ in $k_2$ has payoff $0$). Induction on $m$ yields $t_{\mathrm{dem}}^{2m+1}.\underline{x} = (x, px, 1)$ and $t_{\mathrm{dem}}^{2m+2}.\underline{x} = (px, x, 1)$ for all $x \in (0, p]$, with $px < x$.
- **Theorem 2 (purely angelic 3-state):** $k'_1, k'_2 \in \PR{S}$ strictly valid (at $s=1$ in $k'_2$: $(1-q)+q = 1$, actual payoff $q/q = 1$). Exact period-2 oscillation $(x, y, 0) \leftrightarrow (y, x, 0)$ with $y = q + (1-q)x > x$ for all $x \in [q, 1)$. Duality $t_{\mathrm{ang}}(e) = \underline{1} - t_{\mathrm{dem}}(\underline{1}-e)$ with $p = 1-q$ verified.
- **Corollary 1 (6-state all-$x$):** Valid reduced-grammar guarded formula `L483`; covers $(0, 1) = (0, \frac{1}{2}] \cup [\frac{1}{2}, 1)$ simultaneously.
- **Corollary 2 (payoff-free demonic):** $k^0_i.s.\$ = 0$ identically, $\mathbf{A} = (0,0,1)$, reproduces $t_{\mathrm{dem}}$ identically.
- **Corollary 3 (Cesàro vs. game value):** Fixed points $(x,x,1)$ and $(x,x,0)$ match the proposed game values (no randomized/history-dependent strategy improves Min/Max against the infinite loop payoff $x$), while Cesàro limits $(\frac{1+p}{2}x, \frac{1+p}{2}x, 1)$ and $(x+\frac{q(1-x)}{2}, x+\frac{q(1-x)}{2}, 0)$ strictly disagree at states $0, 1$.
- **Remark 1 & 2:** Sound for $qM\mu$ (note: Remark 2 induction assumes unary closed $\phi(X)$ without extra free variables $Z$).

*(Optional tiny non-blocking nit: `COUNTEREXAMPLE.md` L102 parenthetical `"to \mu.t + x(\nu.t - \mu.t)"` holds for purely probabilistic $qM\mu$ transformers since discrete sub-distribution kernels are $\omega$-continuous and $\omega$-cocontinuous by MCT/DCT; for abstract non-continuous linear $g$ on countable $S$ (e.g. involving a Banach limit), only pointwise convergence holds without continuity. Also `verify.py` L17 `rat_norm_check` is unused.)*

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_mciver_0309024.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  DEM_HALF: ((Fraction(1, 2), Fraction(1, 4), Fraction(1, 1)), (Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)), (Fraction(3, 8), Fraction(3, 8), Fraction(1, 1)))
  ANG_HALF: ((Fraction(1, 2), Fraction(3, 4), Fraction(0, 1)), (Fraction(3, 4), Fraction(1, 2), Fraction(0, 1)), (Fraction(5, 8), Fraction(5, 8), Fraction(0, 1)))
  CLEANROOM_MCIVER_0309024_PASS
  ```
- **Author `verify.py`:** External AST check: `IMPORTS: []`, `BAD: []` (zero imports, zero float/complex/`Div`/`Pow`/`Mod`/`FloorDiv`/`eval`/`exec`/`open`). Run `.venv/bin/python -B -W error -u targets/mciver-cs0309024-fix-x/verify.py` → `exit 0`:
  ```
  test_theorem1_demonic(pairs=6,steps=20)=OK test_theorem2_angelic(pairs=6,steps=20)=OK test_duality(checks=12)=OK test_corollary1_all_x(xs=7)=OK test_corollary2_payoff_free(steps=20)=OK test_corollary3_cesaro=OK test_remark2_payoff_free_no_const(steps=10)=OK
  PASS
  ```
- Directory clean (`COUNTEREXAMPLE.md`, `TARGET.md`, `verify.py`, `notes/`; no `__pycache__/`).
