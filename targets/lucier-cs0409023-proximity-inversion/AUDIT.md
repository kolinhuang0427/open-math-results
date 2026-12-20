# Blind Adversarial Audit (`audit-1`) — `lucier-cs0409023-proximity-inversion`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/cs_0409023.src` (`bl120904.tex`); did **not** read `notes/triage-brief.md`, `notes/scout-5-screen.md`, `notes/scout-2-probe.md`, or `notes/lit-report-watch-2.md`).
- **Date:** 2026-12-20
- **Verdict:** **`PASS`** (zero blocking mathematical, logical, statement-fidelity, or verification defects; 3 minor non-blocking notes below)

---

## 1. Primary Source Fidelity & `CHARTER.md` L15 Compliance

- **Primary source inspected verbatim:** `bl120904.tex` (extracted from `tools/.arxiv_cache/eprint/cs_0409023.src`; Brendan Lucier, *"Proximity Inversion Functions on the Non-Negative Integers"*, `arXiv:cs/0409023v2`, Oct 25, 2004):
  - Definition (L45): $f : \mathbb{N} \to \mathbb{R}_{\ge 0}$ with $|f(a) - f(a+n)| \ge \frac{1}{n}$ for all $a \ge 0, n \ge 1$.
  - Main open problem (L47–51 & L720): optimality of $\sup_{a \ge 0} f(a) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$ (disproving Fon-Der-Flaass's $1 + \varphi$ conjecture, `LSE-CDAM-98-12`).
  - Fibonacci indexing (L57, L122): $F_0 = 0, F_1 = 1$, $u_i = F_{2i}$.
  - Sole `\begin{conj}` (`Conjecture 1`, L722–728): verbatim match to `TARGET.md` L24–28.
  - Table 1 bug (L462): confirmed `y d_k^a 1 1^p 2 1^q 0 w 0 -> y d_k^a 2 1^p 1 1^q 1 w 0` maps valid `(1, 2, 0, 2, 0)` to invalid `(2, 1, 1, 2, 0)` when $p = q = 0, w = 2$.
- **`CHARTER.md` L15 compliance:** **FULL PASS.**
  - Unconditionally settles Lucier's main optimality open problem $M(\infty) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$ (attained by $f_{\mathrm{Lucier}}$; unaffected by any finite-domain typo).
  - Unconditionally settles Conjecture 1 with the mandatory off-by-2 indexing correction $|T| = F_{2n+2}$ (for all $n \ge 2$, $M(F_{2n+2}) = S_{2n+2}$; under Lucier's literal typo $F_{2n}$, $M(F_4) = M(3) = 3/2 \neq 11/5 = S_6$ and $M(F_6) = M(8) = 11/5 \neq 94/39 = S_8$), AND settles the exact full Fibonacci staircase $M(N) = S_k$ for **every** $k \ge 3$ and $F_k \le N \le F_{k+1} - 1$ (plus $M(1) = 0$).
  - Separate future-work questions (`bl120904.tex` L730–732, arbitrary constraint functions $c(n)$) are not claimed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 2 (Lemmas 2.1–2.2, L51–100):** Verified every Fibonacci identity `(F0)`–`(F5)` and telescoping/staircase identity `(T1)`–`(T3)` algebraically and at all boundary indices ($i = 1$, $j = 2$, $k = 1$, $m = 2$). Zero errors.
- **Section 3 (Lower Bound, Lemmas 3.1–3.4 & Theorem 3.5, L103–203):**
  - **Lemma 3.1 (Intersection-Pinning):** Checked $N \ge 2$, $1 \le K < N$, $M - \alpha \ge 0$, nonemptiness of $L, H$, strict gap contradiction ($< 1/N \implies |x-y| \ge N+1$), and relaxed exact-spacing contradiction ($< 1/(N-1) \implies x_2 - x_1 = N$, $|T| = N + K < 2N \implies |H| \le 2$). Airtight.
  - **Lemma 3.2 (Base cases $k = 3, 4, 5, 6$):** Checked value-reversal symmetry $\tilde{f}(x) = M - f(x)$ and domain-reversal symmetry $x \mapsto (N-1) - x$ in $k = 5$ ($N = 5$) and $k = 6$ ($N = 8$), plus all 5 deduction steps at $k = 6$. Airtight.
  - **Lemma 3.3 (Odd step $k = 2m+1$, $m \ge 3$):** Checked $F_{2m-3} \ge F_3 = 2$, $L \cap H = \emptyset$, reversal invariance of $H = \{h_1, h_1 + F_{2m}\}$, $K_2 \subseteq T \setminus H$, Claim 1 ($h_1 + F_{2m-1} \le z_2 \le h_1 + F_{2m-1} - 1$ using $F_{2m-2} F_{2m} > F_{2m-1} - 1$ and $S_{2m+1} - S_{2m-1} = 1/F_{2m-2}$), Claim 2 via $\tilde{f} = M - f$, and $J_L$ final contradiction ($0 < f(y_L) - f(x_L) < 1/F_{2m-1}$ vs $1 \le x_L - y_L \le F_{2m-1}$). Airtight.
  - **Lemma 3.4 (Even step $k = 2m+2$, $m \ge 3$):** Checked strict pinning $N = F_{2m+1}, K = F_{2m}$, $J_L$ forcing $y_L = x_L - F_{2m}$ and $f(y_L) \ge 1/F_{2m}$, $z_H \neq y_L \implies 1 \le x_H - z_H \le F_{2m+1} - 2$, and $F_{2m+1}(F_{2m+1}-2) < F_{2m+1}^2 < 6 F_{2m-1} F_{2m} \le 2 F_{2m-2} F_{2m-1} F_{2m}$ for all $m \ge 3$. Airtight.
  - **Theorem 3.5:** Strong induction covers all $k \ge 3$ and $M(\infty) \ge 1 + \sum_{i=1}^\infty 1/F_{2i}$. Airtight.
- **Section 4 (Self-Contained $f_{\mathrm{Lucier}}$ & Unified Cross-Piece Lemma, Lemmas 4.1–4.4 & Theorem 4.5, L206–364):**
  - **Lemma 4.1:** Verified induction (A)/(B), direct lex order, injectivity, and greedy validity (one tiny non-blocking `<` vs `\le` typo at L223 when $m = 1$; see Section 4 below).
  - **Lemma 4.2:** Verified $(0, 2) \mapsto (1, 1)$ replacement across disjoint open intervals $(r_{t-1}, r_t)$ and reverse-lex ordering. Airtight.
  - **Lemma 4.3:** Verified $F_{2n-1} \equiv 2 1^{n-2}$, $F_{2n+1} \equiv 2 1^{n-1}$, second maximum bound $S_{2n+1} - 1/F_{2n-2} + 1/F_{2n}$ (both $l = n-1$ and $l \le n-2$), strict margins $+1/F_{2n+1} < S_{2n+1}$ and $+2/F_{2n+1} < S_{2n+2}$, and convergence via $F_{2i} \ge 2^{i-1}$. Airtight.
  - **Lemma 4.4 (Unified Cross-Piece Lemma):** Verified Steps 1–5 (including validity of $x_D$ in Step 3 when $d_k^Y = 1$, and all three local moves in Step 4) and exact formulas for `(A1)`, `(A2)`, `(B1)`, `(B2)`. Confirmed exhaustively over all actual $(X, Y)$ pairs for $m = 1..4$. Airtight.
  - **Theorem 4.5 (Validity of $f_{\mathrm{Lucier}}$ on $\mathbb{N}$):** Verified minimal counterexample, No-Between, highest-digit subtraction, Subcase 1a ($k = n-1$ and $k \le n-2$, noting L329 $2 u_{k+1} + \sum_{i=k+2}^n u_i - u_k = (u_{k+1} - u_k) + \sum_{i=k+1}^n u_i = F_{2k+1} + (F_{2n+1} - F_{2k+1}) = F_{2n+1}$), Subcase 1b via Lemma 4.4, and Case 2's 4 block rewrites (length preservation, validity, and strict increase of both leftmost and rightmost differing digits — completely repairing Lucier's Table 1 L462 bug!) plus uniform $b - a = u_j$ and Lemma 2.2(1) bound. Airtight.
- **Section 5 (Upper Bounds, Theorems 5.1 & 5.2, L367–462):**
  - **Base cases ($N \le 4$):** Verified all 6 pairs for $(1/2, 3/2, 0, 1)$.
  - **Theorem 5.1 ($g_n$, $n \ge 2$):** Verified maxima $g_n(0) = S_{2n+2}$ and $\max_{a \ge 1} g_n(a) = g_n(F_{2n+1}) = S_{2n+1}$, greedy shift identities for Block 1 ($x + u_n < u_{n+1}$) and Block 2 ($y + u_{n+1} < 2 u_{n+1}$), strict order preservation ($\delta_n < 1/(F_{2n+2} - 1)$), and Lemma 4.4 cases `(A1)`–`(B2)` (tight equality in `(A1)`). Airtight.
  - **Theorem 5.2 ($G_n$, $n \ge 2$):** Verified maximum $G_n(F_{2n+1}) = S_{2n+2}$, all three greedy shift identities ($d_{n+1}^X = 1$, $d_{n+1}^X = 2$, $d_{n+2}^X = 1$), exact differences $c_1 - c_2 = \delta_n$ and $c_2 - c_3 = \frac{2}{F_{2n+1} F_{2n+2} F_{2n+4}}$, strict order preservation ($c_1 - c_3 < 1/(F_{2n+3}-2)$), and Lemma 4.4 cases `(A1)`–`(B2)` at $m = n + 1$ (`(A1)` impossible since $y - x \le F_{2n+3} - 2$; tight equality in `(A2)`). Airtight.
  - **Completion (L454–462):** Covers every $N \ge 1$ and $N = \infty$ with zero gaps.

---

## 3. Independent Verification & `verify.py` Audit

- **Author `verify.py` run:** `.venv/bin/python -B -W error -u targets/lucier-cs0409023-proximity-inversion/verify.py` — **exit `0`** (`ALL EXACT CHECKS PASSED.`).
- **External AST audit (`verify.py`, 515 lines):** `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, imports strictly `fractions.Fraction` and `sys`).
- **Clean-room adversarial script (`audit1_lucier.py`, zero-float `Fraction`):**
  - Tested every stated boundary inequality in Sections 2–5 up to $m, n = 100$ (spotting L223 `<` vs `\le` at $m = 1$; all other inequalities passed strictly).
  - Exhaustively verified Lemma 4.4 over ALL actual $(X, Y)$ pairs for $m = 1..4$: `3, 8, 21, 55` No-Between pairs (`F_4, F_6, F_8, F_{10}`), 100% falling inside `{A1, A2, B1, B2}` (with zero unexpected survivors).
  - Exhaustively verified all `105` minimal No-Between pairs of Theorem 4.5 up to $F_{10} = 55$ (`0` violations).
  - Confirmed `bl120904.tex` Table 1 L462 invalidity bug (`(1, 2, 0, 2, 0) -> (2, 1, 1, 2, 0)`).
  - Independently confirmed exact $M(1)..M(8)$ (no symmetry assumption for $N \le 7$; domain reversal for $N = 8$).
  - Independently verified $g_n$ ($n = 2..6$), $G_n$ ($n = 2..5$), and tight equality pairs $(0, F_{2n+1})$ for $g_n$ and $(F_{2n+1}, 2 F_{2n+1})$ for $G_n$.

---

## 4. Minor Non-Blocking Notes (Optional Polish on Promotion)

1. **`PROOF.md` L223 (`<` vs `\le` at $m = 1$):** Writes `$a < u_{m+1} = 2 u_m + F_{2m-1} < 3 u_m$`. At $m = 1$, $u_1 = F_2 = 1$, $F_1 = 1$, and $u_2 = 3 = 3 u_1$, so the final inequality is `<= 3 u_m` (strict for all $m \ge 2$). Since $a < u_{m+1}$ is already strict, $a < 3 u_m$ and $d_m^a = \lfloor a / u_m \rfloor \in \{1, 2\}$ hold unconditionally for all $m \ge 1$.
2. **`TARGET.md` L31 (pre-proof screening draft):** States *"NOT $|T| = 3 = F_4$, where the minimum is $1$"*; the exact value is $M(3) = 3/2$ (correctly stated in `PROOF.md` L26). Update along with `status`/`owner` upon promotion.
3. **`PROOF.md` L42 & Lemma 4.4 `(B1)`:** L42 omits the trailing `0` in its informal quote of `bl120904.tex` Table 1 L462 (invalidity for $w \in 1^* 2 \{0,1,2\}^*$ is unchanged); and in Lemma 4.4, case `(B1)` is actually vacuous under No-Between (since $x_D = y, d_{m-1}^Y, 2, 0$ is valid and separates $X$ and $Y$), which only strengthens Lemma 4.4 while `(B1)` is still validly verified in Theorems 4.5, 5.1, and 5.2.

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** → handed directly to idle watcher **`@watch-1`** (strictly distinct from Step-0 watcher `watch-2` `#1483` and Gate 2 watcher `watch-3` `#1503`), carrying Gate 2's Residual Scope from `notes/novelty-gate2-watch-3.md` §4.
