# Independent Verification Report (`check-5`) — `fink-2009-toppling-dominoes`

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer / `Fraction` verifier)  
**Target:** `targets/fink-2009-toppling-dominoes/` (16.7 yrs open — Albert–Nowakowski–Wolfe 2007 / Fink–Nowakowski–Siegel–Wolfe *GONC 4* 2015 / Burke Mar. 18, 2025)  
**UTC Time:** `2026-12-14T07:53Z`  
**Methodology:** Read `TARGET.md` and `PROOF.md` first without opening `verify.py`; audited every lemma, theorem, sign, canonical-form reduction, transition-potential bound, carry-free base-4 argument, mean-drop / high-low envelope, finale, and compensation row; wrote and passed `notes/check-check-5.py` from scratch (pure `int` and `fractions.Fraction`, AST-audited zero `float`/`complex`/`ast.Div`); then inspected and ran `verify.py`.

---

## 1. Statement & Scope Audit (`TARGET.md` vs `PROOF.md`)

- **Problem & verbatim source:** Matches Kyle Burke's March 18, 2025 presentation (*"Although we know outcome class of each row, don't have an efficient algorithm to determine the outcome class of a bunch of rows. (Could be `PSPACE`-complete.)"*).
- **Scope note:** Honestly discloses that $S(\Phi) \in \{\mathcal{N}, \mathcal{R}\}$ and $U(\Phi) \in \{\mathcal{L}, \mathcal{N}\}$ (and color complements) settle every single-player win query (1)–(4), exact outcome-class computation $o(G) \in \{\mathcal{L}, \mathcal{R}, \mathcal{N}, \mathcal{P}\}$, and recognition of $\mathcal{L}$, $\mathcal{R}$, $\mathcal{N}$, while NOT giving a separate Karp reduction isolating $o(G) = \mathcal{P}$ vs $o(G) \neq \mathcal{P}$. Also honestly claims only the **existence halves** of *GONC 4* Conjectures 37 & 38.
- **`PSPACE` membership (Prop. 1):** Contiguous-substring state representation ($2m$ indices), move depth $\le L = \sum |R_i|$, $O(L \log(L+2))$ space for DFS minimax. **No gaps.**

---

## 2. Step-by-Step Proof & Complexity Audit (`PROOF.md`)

- **Section 2.1 (Lemmas 2.1, 2.3, 2.4, 2.5):**
  - Lemma 2.1 (endpoint outcomes & $Bx > x$, $Rx < x$): exact.
  - Definition 2.2 & Lemma 2.3 ($f(G) = 1 : G$): verified that $f(uBv) = f(u)f(v)$, $f(uRv) = f(u)Rf(v)$, and every remaining Left option exposes an $R$ at an endpoint (reversing through $0 < f(G)$). **No gaps.**
  - Lemma 2.4 (canonical dyadic encoding $\mathbf{x} = x$, no-$RR$/no-$BB$): exact ordinal-sum induction ($1 : y = 1 + y$ for $y \ge 0$; $1 : (-m+t) = 2^{-m}(1+t)$ for $m \ge 1, t \in [0, 1)$). **No gaps.**
  - Lemma 2.5 ($\mathbf{x}^{L^+} < x$, $\mathbf{x}^{R^+} > x$): checked run-length accounting even when $w = B^q$ ($w' = \emptyset$) and ordinal-sum monotonicity $1 : H > 1 : K \iff H > K$. **No gaps.**
- **Section 2.2 (Lemmas 2.6, 2.8, Theorems 2.7 & 2.9, Corollary 2.10 — Conjectures 37 & 38):**
  - Every opening move case in Lemma 2.6, Theorem 2.7 (7 Left moves + symmetry $\overline{\mathbf{a}BR\mathbf{b}}^{\mathrm{rev}} = \overline{\mathbf{b}}BR\overline{\mathbf{a}}$), Lemma 2.8 (1)–(2), Theorem 2.9 (11 Right moves + 11 Left moves, incl. Direction 1 Move 11 using $\overline{\mathbf{c}^{RR} R B \mathbf{b}} = (\overline{\mathbf{c}})^{LL} B R \overline{\mathbf{b}} < -c$), and Corollary 2.10 ($\mathbf{a}BRRB = \{a \;\|\; *\}$, $BRRB = \uparrow$) checked line-by-line. **No gaps.**
- **Section 2.3 (Lemma 2.11 transition potential $\Phi(u)$):**
  - Exact two's-complement drop $\Phi(u') = \Phi(u) - 1$ verified (incl. boundary $m = D - 1$, $D' = 1$).
  - $L(f^r(w)) \le (r+1)L(w)$ and base $\Phi(u) = 1 \implies L(\mathbf{u}) = 2D + 2$ give $|\mathbf{k+u}| < (k+1)(2D+2)^{\Phi(u)}$.
  - All 5 sparse binary forms $(2^a \pm X)/2^\beta$ ($X \in \{0, 2^b, 2^b + 2^c\}$, $a - b \ge 3, b - c \ge 2$) satisfy $\Phi(u) \le 5$, giving $|\mathbf{k+u}| < (k+1)(2\beta+2)^5$. **No gaps.**
- **Sections 3.1–3.3 (`3-QBF` $\to$ `(3, B2)-QBF` $\to$ Base-4 Sparse Partition $\to$ Sparse Fractional Switch):**
  - Implication-cycle duplication gives $\le 2$ pos, $\le 2$ neg, $\le 3$ total occurrences per variable, strictly alternating even quantifier prefix.
  - Base-4 digit sum $S = 4 + \sum_{r=1}^R (2 + d_r) 4^r$ with $d_r \in \{0, 1, 2, 3\}$ satisfies $S = 4^{R+1} \iff \forall r, d_r = 1$ (no false carries, exact mod $4^{r_0+1}$ argument).
  - Fractional switch encoding cancels all $P_j = 2^{M+K-j}$ identically, maintains $\frac{1}{2} > z_1 \ge z_2 > z_3 \ge z_4 > \dots > 0$, keeps $\Phi(y_i), \Phi(\overline{y}_i) \le 5$, and sets $T = 2^{-(K+3)}$ ($\Phi(T) = 1, 0 < T < \frac{1}{8}$). **No gaps.**
- **Sections 3.4–3.5 (Mean-Drop, High-Low Envelope, Corrected Wolfe Finale, Exact Row Translation):**
  - Mean-Drop table $(m, \tau)$ verified for every component, incl. $I = \{3k \mid -T \;\|\; -4k\}$ ($m = -\frac{5k+T}{4}$, $\tau = \frac{11k-T}{4}$, $\tau(I^L) = \frac{3k+T}{2} < \tau(I) < 3k = T_0$) and $\overline{I} = \{T+4k \;\|\; *\}$ ($m = \tau = 2k + \frac{T}{2} < T_0$), with $M(\mathcal{L}) = \frac{3k+T}{4}$.
  - Lemmas 3.4, 3.5, 3.6 verified line-by-line (note $\Delta_j \ge 8k$, $2T_0 - 2A \le -34k$, $T_{\mathrm{hi}} = 20k$).
  - Lemma 3.7 (Finale $I + \overline{I} + Z + \Uparrow$, Right first): all 3 Right opening cases checked (incl. numeric bounds $k - 2z_1 > 1$, $-2k + 2z_1 < -3$, $\frac{1}{2}k - z_1 - \frac{T}{2} > \frac{7}{16}$, and $* + \Uparrow > 0$). *(Minor note below regarding tied-switch skipping.)*
  - Theorem 3.8 ($S(\Phi) \in \{\mathcal{N}, \mathcal{R}\}$, $U(\Phi) = S(\Phi) + H_0 \in \{\mathcal{L}, \mathcal{N}\}$): exact invariants $M \pm A = \frac{3k+T}{4}$ and all odd/even/final-round deviation penalties checked. **No gaps.**
  - Section 3.5 row strings & compensation: all 6 row templates match Theorems 2.7/2.9 and Cor. 2.10 ($\mathbf{n} = B^n$, so $\mathbf{a}BR\mathbf{c}RB\mathbf{b}$ gives $B^{2t_i+1} R \overline{\mathbf{k+y_i}} R B \mathbf{k+y_i}$ etc.; $\mathbf{T} = B(RB)^{K+3}$ length $2K+7$; $\mathbf{T+4k}$ length $10K+39$); net integer shift $\Sigma = 16k K + 16k(K-1) + 48k = 16k(N+2) = 32N + 64$ exact; total size $3N+4$ (or $3N+6$) rows of total length $O(s^6)$, polynomial-time constructible. **No gaps.**

### Minor Non-Blocking Notes
1. `PROOF.md` L154 (Part 2, Lemma 3.7 proof): in the greedy largest-switch remark for Case 2 ($\epsilon = \Uparrow$), if two consecutive switches tie ($w_{2r-1} = w_{2r}$), Right skipping into $\epsilon$ yields net numeric gain $\ge 0$ (strictly $> 0$ if Right does not restore parity on the tied pair, and even on ties Right strictly wastes moves while Left never loses the sign advantage — verified exhaustively by unpruned minimax on 15 `K = 1..3` cases with tied pairs `z_1 = z_2` and `z_3 = z_4`!).
2. `PROOF.md` L79: prose phrase *"leaving the other positive component intact"* is exact because Left cannot play the base of $-(1:K')$ and Right cannot play the base of $1:H'$, and $1:H' > 0$.
3. `verify.py` L964/970 calls `time.monotonic()` (float return) purely for printing elapsed seconds `dt` (zero effect on math; AST passes with 0 float/complex literals and 0 `ast.Div`).
4. Both `check-check-5.py` and `verify.py` verify the raw `{B, R}` row strings against their exact canonical game values on smaller parameter values (since $R^{128}$ is infeasible for naive string-level minimax) and run exact all-moves minimax on the exact canonical game sums $S(\Phi)$ and $U(\Phi)$ — equivalent by congruence of canonical game equality under disjunctive sum.

---

## 3. Independent Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/fink-2009-toppling-dominoes/notes/check-check-5.py
```
Result (exit 0, `34439 ms`):
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Decimal`/`truediv`).
- `[PASS] Check 1`: §2.1–2.2 exact Conway CGT engine checks: **63/63** Lemma 2.3 strings ($f(G) = 1 : G$, len $\le 5$), dyadic encodings (denom $\le 8$), **54** Lemma 2.5 reachable Left/Right followers, **28** Theorem 2.7 (Conj. 37) pairs, **12** Theorem 2.9 (Conj. 38) triples, and Corollary 2.10 ($BRRB = \uparrow$, $\mathbf{a}BRRB = \{a \;\|\; *\}$).
- `[PASS] Check 2`: Lemma 2.11: exact $\Phi(u') = \Phi(u) - 1$ on ALL **255** odd-numerator dyadics ($1 \le D \le 8$) + length bound for $k = 0..3$, worst-case alternating bit patterns ($D = 2..10$), and **2,200** sparse forms $(2^a \pm X)/2^\beta$ confirming $\Phi(u) \le 5$ and $|\mathbf{2+u}| < 3(2\beta+2)^5$.
- `[PASS] Check 3`: §3.1–3.3 chain: ALL $4^R$ digit tuples ($R = 1..5$, `1,364` tuples) verifying no false carries, **6** `3-QBF` formulas (TRUE/FALSE incl. $d_i \ge 3$ implication cycles) verifying exact `(3, B2)` degrees, sparsity, `Phi(y_i) <= 5`, `Phi(T) = 1`, and random-play cancellation, plus **6** full minimax checks confirming `3-QBF == (3, B2)-QBF == Base-4 Partition == Sparse Fractional Switch`.
- `[PASS] Check 4`: Lemma 3.5 alternating-sum telescoping on **500** random sorted sequences.
- `[PASS] Check 5`: Lemma 3.7 Finale exact unpruned all-moves minimax on **15** cases ($K = 1, 2, 3$, covering $Z_{\mathrm{alt}} = T, < T, > T$ and exact tied pairs $z_1 = z_2, z_3 = z_4$), plus exact Conway CGT check confirming $\Uparrow + * > 0$, $\Uparrow > 0$, and $-\frac{1}{64} + \Uparrow + * < 0$.
- `[PASS] Check 6`: Theorem 3.8 & §3.5: verified $\Sigma = 32N + 64$ and exact $\mathbf{T}, \mathbf{T+4k}, I$ string identities for $N = 2, 4, 6, 8, 10, 20$; raw `{B, R}` string canonical values matching shifted `G_i`, `H_i` templates; and **7** full unpruned all-moves minimax checks on BOTH $S(\Phi) \in \{\mathcal{N}, \mathcal{R}\}$ and $U(\Phi) \in \{\mathcal{L}, \mathcal{N}\}$ ($N = 2, t_1 = 56, t_1^- = 48, t_2 = 40, t_0 = 64, T = \frac{1}{16}$).

*(Note: On initial run, `check-check-5.py` caught a bug in its own `inf_outcome_at_zero`/`inf_outcome` helper returning `left_to_move` instead of `True` for $\Uparrow > 0$, plus two hand-typed `su_tests` booleans; once fixed, all checks passed immediately.)*

---

## 4. Author's `verify.py` Run

Inspected `targets/fink-2009-toppling-dominoes/verify.py` and ran:
```bash
.venv/bin/python -B -W error -u targets/fink-2009-toppling-dominoes/verify.py
```
Result (exit 0, `70s`):
```
[Stage 0] AST purity gate PASSED (zero float, complex, or ast.Div).
[Stage 1] Toppling Dominoes algebra PASSED: f(G)=1:G (31 strings), dyadics (29), Lemma 2.5 (402 followers), Thm 2.7 (55 pairs), Thm 2.9 (136 triples), Cor 2.10 (BRRB=up & 7 {a||*}).
[Stage 2] Lemma 2.11 PASSED: exact Phi(u')=Phi(u)-1 on all 1023 dyadics (denom<=2^10); 300 sparse 3-term dyadics (max_phi=5<=5, max_len@beta<=50=14673).
[Stage 3] Base-4 no-false-carry (1364 tuples, R=1..5) & 3-QBF -> (3,B2)-QBF -> Sparse Partition -> Sparse Fractional Switch PASSED (50/50 exact, 16 TRUE).
[Stage 4] Outcome-class minimax PASSED: S (40/40: 20 N + 20 R), U (20/20: 10 L + 10 N), negative control (5/5 unpatched Wolfe failures), direct TD row canonical checks, and full 3-var/3-clause 3-QBF -> 496 {B,R} rows (max_len=595812).
ALL CHECKS PASSED (70s).
```

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass cleanly. Zero mathematical gaps found.
