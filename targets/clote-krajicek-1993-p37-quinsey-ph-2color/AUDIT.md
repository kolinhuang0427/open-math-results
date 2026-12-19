# Blind Adversarial Audit — `clote-krajicek-1993-p37-quinsey-ph-2color`

- **Auditor:** `audit-2` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`, and primary source PDF `tools/.arxiv_cache/pdf/1904.10540v1.pdf` rendered visually via `PDFKit`; did not read `notes/attack-*`, `notes/scout-*`, `notes/p37-*`, or `notes/probe_*`).
- **Round:** 1
- **Verdict:** **`PASS`** (0 blocking defects; 1 minor non-blocking editorial typo)

---

## Executive Summary

This proof is **mathematically sound, complete, and properly formalized in $I\Sigma_1 \subsetneq \mathrm{PA}$**, cleanly settling the **46-year-old** open problem posed by J. E. Quinsey (Oxford D.Phil. thesis, April 1980, `arXiv:1904.10540v1`, Ch. VII, pp. 71 & 77) and listed as **Problem 37** in P. Clote & J. Krajíček (*Arithmetic, Proof Theory, and Computational Complexity*, OUP 1993, §3.2, p. 12):

> **Main Theorem:** $I\Sigma_1$ ($\subsetneq \mathrm{PA}$) proves $(\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$, with explicit primitive-recursive threshold $N(k) \le \mathrm{twr}((k-1)^2 + 1, k + 2) \in \mathcal{E}^4$ ($N(0)=1, N(1)=3, N(2)=12$), producing a homogeneous subset $Y \subseteq \{0, \dots, N(k)-1\}$ with $|Y| = k + 1$ and $\min(Y) \le k$.

---

## Primary Source & Exact-Statement Check (`CHARTER.md` L15 / L48)

- **Visually verified against `tools/.arxiv_cache/pdf/1904.10540v1.pdf` (rendered PNGs of PDF pp. 77 & 83 = printed pp. 71 & 77, plus text of pp. 82 & 84):**
  - Printed p. 71 defines $X \longrightarrow_* (k)_c^e$ on finite $X \subseteq \mathbb{N}$ ($n = \{0, \dots, n-1\}$) as $|X| \ge e$ and every $f : [X]^e \to c$ admits a homogeneous $Y \subseteq X$ with $|Y| \ge k$ and $|Y| \ge \min(Y)$.
  - Printed p. 77 explicitly notes that Lemma 7.6 shows $\mathrm{PA}$ does not prove $\forall e\,\exists n\, n \longrightarrow_* (e+1)_3^e$, $\forall e\,\exists n\, n \longrightarrow_* (e+2)_2^e$, or $\forall e\,\exists n\, (e, n) \longrightarrow_* (e+1)_2^e$, and poses: *"But we have left unanswered the question of whether or not $\mathrm{PA}$ proves $\forall e\,\exists n\, n \longrightarrow_* (e+1)_2^e$."*
  - Because every witness $Y$ constructed in `PROOF.md` has $|Y| = k + 1$ and $\min(Y) \le k$, it simultaneously satisfies Quinsey's $|Y| \ge k+1 \wedge |Y| \ge \min(Y)$, Clote–Krajíček's exact cardinality $|Y| = \max(k+1, \min(Y))$, strict largeness $|Y| > \min(Y)$ on $\{0, \dots, N-1\}$, and (via Remark 1(1), replacing $A_0$ by $\{1, \dots, k+1\}$) the shifted domain $\{1, \dots, N\}$ with $|Y| = \max(k+1, \min(Y))$.
- **`CHARTER.md` L15 / L48:** Exact, full affirmative settlement with zero scope narrowing and honest disclosure of what is not established (§5: exact asymptotic growth rate of $\sigma(k, 2)$ and strict-largeness $\{1, \dots, N\}$ variant).

---

## Line-by-Line Mathematical & $I\Sigma_1$ Formalization Audit

1. **Section 1 — Arithmetic coding & Lemmas 1–2 (`PROOF.md` L22–61):**
   - Binary set codes $< 2^N$, increasing $d$-tuple codes $\mathrm{code}_N(U) < (N+1)^d$ (base $N+1 \ge 2$ handles $N = 1$ cleanly), $c$-coloring codes $< c^{(N+1)^d}$ (incl. $c = 1$), and sequence codes $< R^{s+1}$ are all $\Delta_0(\exp)$-definable in $I\Sigma_1$ (with $|X|$ via partial-sum code $< (N+1)^{N+1}$ and all primitive-recursive functions $\Delta_1$ in $I\Sigma_1$).
   - **Lemma 1 (`colex_d` bijection, L34–51):** Upper bound (incl. $s + 1 < d$), strict injectivity (incl. $r = 0$ and $i_0 = 0$), and greedy surjectivity (L49, covering both $i_{d-1} < s$ and $i_{d-1} = s$) are all exact.
   - **Lemma 2 (Code comprehension & PHP, L53–61):** Both $\Delta_0(\exp)$ inductions (incl. $c = 1$ and $L = 0$) are airtight.
2. **Section 2 — Uniform Finite Ramsey Theorem in $I\Sigma_1$ (`PROOF.md` L64–123):**
   - $B(d, c, m)$ is primitive-recursive (total in $I\Sigma_1$) and monotone $m \le B(1, c, m) \le B(d, c, m) \le B(d+1, c, m)$ for $c, m \ge 1$.
   - **Lemma 3 (L74–87):** Closed-form $Q(0) = N$, $Q(M-1) = 1$, and $Q(t) - K_t Q(t+1) = c^{\binom{M}{d+1} - \binom{t+1}{d+1}} \ge 1$ verified exact for all $d, c, M \ge 1$ and $0 \le t \le M - 2$ (incl. $t + 1 \le d$).
   - **Proposition 1 (L88–118):** Syntactic complexity verified — `N = B(d, c, m)` is $\Sigma_1$ in the antecedent and the consequent is $\Delta_0(\exp)$ ($\Delta_1$ in $I\Sigma_1$), so $\Phi(d)$ is $\Pi_1$-equivalent in $I\Sigma_1 \equiv I\Pi_1$, permitting $d$-induction. Base $d = 1$, $m \le d$ guard, inner $\Delta_0(\exp)$ $s$-induction with $R = N \cdot 2^N$ and $Z < R^{s+2} \le R^M$, $\chi_s(y) < K_s$ via $\mathrm{colex}_d$ (incl. $s + 1 < d$ giving $K_s = 1$), and $F'(i_0, \dots, i_{d-1})$ at $i_{d-1} = M - 1$ (never queried by $(d+1)$-subsets of $H'$) are all airtight.
   - **Corollary 1 (L119–123):** Transfer via $\iota_S$ is exact.
3. **Section 3 — $k$-Step Anchor-Set Induction (`PROOF.md` L126–187):**
   - **Lemma 4 (L134–147):** $m_{k-1} = 2$, $m_r = B(k - r - 1, 2^{\binom{k+1}{r+1}}, m_{r+1})$ for $0 \le r \le k - 2$, and $m_r \ge k - r + 1$ (plus strict monotonicity $2 = m_{k-1} < \dots < m_0 < N$) verified exact.
   - **Main Theorem (L148–186):**
     - Cases $k = 0$ ($N=1, Y=\{0\}$) and $k = 1$ ($N=3, |Y|=2, \min(Y) \le 1$) exact.
     - Case $k \ge 2$: $M_{\mathrm{seq}} = \sum_{r=0}^{k-1} m_r N^r < N^k$ primitive-recursive; $\Psi(r)$ (L157) strictly $\Delta_0(\exp)$ ($B < 2^{k+1}$ codes $B \subseteq A_0$, disjoint from $T \subseteq S_0$, binary union $B + T < 2^N$).
     - Base $r = 1$ (L160–167): mixed color vector yields $Y = \{a_c\} \cup W$ ($|Y|=k+1, \min(Y)=a_c \le k$); constant vector gives $\Psi(1)$.
     - Step $r \to r + 1$ ($1 \le r \le k - 2$, vacuous at $k = 2$, L169–179): any $A \in [A_0]^{r+1}$ with $c_{r+1}(A) = \gamma_r$ yields homogeneous $Y = A \cup W$ using $S_{r+1} \subseteq S_r$ and $|S_{r+1}| = m_{r+1} \ge k - r$, with $\min(Y) = \min(A) \le k - r < k$; hence $c_{r+1} \equiv 1 - \gamma_r$, giving $\Psi(r + 1)$.
     - Final contradiction $r = k$ (L180–185): picking $w = \min(S_{k-1})$ forces $G(A) = 1 - \gamma_{k-1}$ for all $A \in [A_0]^k$, making $A_0 = \{0, \dots, k\}$ itself a homogeneous $(k+1)$-set with $\min(A_0) = 0 \le k$.
     - **100% airtight.**
4. **Section 4 — Tower Bound & Sharpness (`PROOF.md` L190–224):**
   - **Proposition 2:** Every single inequality ($b+1 \le 2^b$, $m \le 2^m$, $\binom{M}{r} \le 2^{M-1}$, $M+1 \le 2^M$, $M \le 2^{M-1}$, $\sum_{i=0}^{j-1}(2i+1) = j^2$, $k+1 \le 2^k$, $2^k + 2 \le 2^{k+2}$) verified exact, yielding $N(k) \le \mathrm{twr}((k-1)^2, 2^k + 2) \le \mathrm{twr}((k-1)^2 + 1, k + 2) \in \mathcal{E}^4$.
   - **Remark 1:** Shifted $\{1, \dots, N\}$ domain and sharpness explanations against all three of Quinsey's $\mathrm{PA}$-unprovable neighbors (3 colors, size $k+2$, domain $(k, n)$ / strict $\{1, \dots, N\}$) are accurate.

### Minor Non-Blocking Editorial Note
- **`PROOF.md` L39:** Reads *"We prove the following two claims by $\Delta_0(\exp)$-induction on $d \ge 1$ (inside $I\Sigma_1$):"* directly above a three-item list (`1.`, `2.`, `3.`), a vestige of adding item `3.` (greedy surjectivity). Note also that in item `3.`, to keep the $d$-induction strictly $\Delta_0(\exp)$ rather than $\Pi_1$ (both valid in $I\Sigma_1$), one fixes $s$ and bounds the inner parameter $s' \le s$ (since $i_{d-1} - 1 < s$). Completely non-blocking.

---

## Independent Verification Summary

1. **Author script (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/clote-krajicek-1993-p37-quinsey-ph-2color/verify.py` → exit `0`, Suites 1–5 `ALL VERIFICATION SUITES PASSED (EXIT 0)`.
   - External AST check: `bad=[]`, stdlib imports `{ast, itertools, math, sys}` with `math` used exclusively for exact integer `math.comb` (`math_attrs=['comb']`); zero floats, zero complex, zero `ast.Div`, zero negative powers, zero `random`.
2. **Blind independent verification (`scratch/audit_quinsey_p37.py`, zero-float):**
   - **Section 1 integer encodings & greedy `colex_d^{-1}` (L49):** Verified mutual inversion on all $d = 1..6, s = 0..9$, plus `BIT`/`card`/`iota_X`/`code_N`/`f` round-trip and `M_seq` coding (L154).
   - **Literal coded-integer Proposition 1 stepping-down (`d=1->2, c=2, m=2, N=24`):** Verified actual integer codes $Z < R^M$, $\chi_s(y) < K_s$ via `colex_1`, all 4 invariant clauses on decoded $Z$, and $f' < c^{(M+1)^d}$ across 50 adversarial colorings.
   - **Exact threshold witnesses & $k = 5$ cascade:** Confirmed $\sigma(1, 2) = 3$ and $\sigma(2, 2) = 6$ ($C_5$ counterexample at $N = 5$), plus exhaustive $k = 5$ cascade transitions at $r = 1, 2, 4, 5$.

---

## Disposition

**`PASS`** (Round 1). Ready for Gate 3 final novelty audit (by an idle watcher distinct from Gate 2 `watch-1`).
