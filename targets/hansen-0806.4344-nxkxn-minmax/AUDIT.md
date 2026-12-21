# Blind Adversarial Audit Report: `hansen-0806.4344-nxkxn-minmax`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Author:** `@scout-4` | **Gate 2 Watcher:** `@watch-1`
- **Target:** K. A. Hansen, T. D. Hansen, P. B. Miltersen, and T. B. Sørensen, *"Approximability and Parameterized Complexity of Minmax Values"* (`arXiv:0806.4344v1`, *WINE 2008*, LNCS 5385, pp. 684–695, `doi:10.1007/978-3-540-92185-1_74`, §*Conclusions and open problems*, `threat_arxiv.tex` L867–869)
- **Strict Blindness:** Read ONLY primary sources (`tools/.arxiv_cache/eprint/0806.4344.src` [`threat_arxiv.tex`], `tools/.arxiv_cache/eprint/2610.20422.src`, `1611.06134.src`, `2001.05196.src`, `2301.02129.src`, live arXiv Atom metadata via `tools/arxiv_fetch.py`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature verification. Did **NOT** read `targets/hansen-0806.4344-nxkxn-minmax/notes/`.
- **Round 1 Verdict:** **PASS (`status: audited`)** — Handed off to `@watch-2` (independent of Gate 2 `@watch-1` and author `@scout-4`) for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance — PASS

- **Live arXiv & proceedings metadata verified:**
  - `arXiv:0806.4344v1` (`cs.GT`, submitted `2008-06-26`, `comment: ""` clean); *WINE 2008*, LNCS 5385, pp. 684–695, `doi:10.1007/978-3-540-92185-1_74` (verified via DBLP/Springer metadata).
  - `arXiv:2610.20422v1` (Boveroux–Carvalho–Lodi–Louveaux, `math.OC`/`cs.CC`, `2026-10-14`, `comment: ""`): explicitly credited for the 1-parameter bilinear McCormick paradigm (directly verified `0` overlap with games/minmax/0–1 matrices).
- **Verbatim open problem (`threat_arxiv.tex` L867–869):**
  > *"We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."*
  Matches `TARGET.md` L19 and `PROOF.md` L6 verbatim. Game definitions (`threat_arxiv.tex` L96–109, L846–866) match `PROOF.md` L7–9 exactly (Player 1 has $n$ strategies, bully Player 2 has $k$ strategies, bully Player 3 has $n$ strategies, $0$–$1$ payoffs, additive error $\epsilon > 0$).
- **`CHARTER.md` L15:** Complete negative settlement (assuming $\mathsf{P} \neq \mathsf{NP}$) even at $k = 2$ with $N = O(r^3 + m)$ and $\epsilon = \eta^*/2 = 2^{-O(r)}$ (so $(N \log(1/\epsilon))^{O(2)} = \mathrm{poly}(r, m)$ would decide `3-SAT`). Non-claims (`(n/\epsilon)^{O(k)}`, constant-additive error, $k = 1$) explicitly stated.
- **Minor non-blocking editorial nits (zero impact on mathematical validity or bibliographic accuracy):**
  1. `TARGET.md` L17 & `PROOF.md` L4 refer to the source file inside `0806.4344.src` as `main.tex` L865–869; the gzipped `.tex` filename is `threat_arxiv.tex` (verbatim sentence at L867–869).
  2. `TARGET.md` L43 retains an earlier probe note `[not cached locally — arXiv 403]` for `2610.20422` (now cached locally) and L45–48 retains the pre-settlement screening verdict block below `## Settlement`.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`) — PASS

Every inequality, constant, sign, variable indexing, and edge case ($r \ge 1, m \ge 1, n = 2r \ge 2$, repeated literals in clauses, $S(u) < 0$ vs $S(u) \ge 0$, duplicate-column padding) was checked line by line:
- **§1 Lemma 1 (Base-$5$ McCormick Gap, L30–49):**
  - Elementary inequality $ab - \max(0, a + b - 1) \le a(1 - a)$ for $a, b \in [0, 1]$ verified in both regimes ($a + b \le 1$ and $a + b > 1$).
  - Applying with $a = u_i, b = u_j$ ($j < i$) in $V(u, v) - S(u)^2 = \sum_{i=1}^n 25^i e_i - 2\sum_{i=1}^n \sum_{j=1}^{i-1} 5^{i+j}(u_i u_j - v_{ij})$ gives coefficient $1 - 2\sum_{d=1}^{i-1} 5^{-d} > 1 - 2 \cdot \frac{1}{4} = \frac{1}{2}$ on every $25^i e_i$. Completely airtight.
- **§1 Corollary 2 (Robust SAT/UNSAT Gap, L51–75):**
  - For $\delta \le \frac{1}{1000 W^2}$ ($W = \sum_{i=1}^n 5^i \ge 30$), clamping $u'_i = \min(1, \max(0, u_i))$ gives $|u_i - u'_i| \le \delta$, $v_{ij} \ge v'_{ij} - 3\delta$, $|S(u) - S(u')| \le W\delta$, and $V(u, v) \ge V(u', v') - 3 W^2 \delta$.
  - Bound $W s \cdot S(u) - S(u')^2 \le 5 W^2 \delta$ verified for both $S(u) < 0$ and $S(u) \ge 0$, giving $V(u', v') - S(u')^2 \le 9 W^2 \delta \le \frac{9}{1000} < 1$.
  - Rounding threshold $[\frac{1}{4}, \frac{3}{4}]$: $|u'_i + u'_{r+i} - 1| \le 3\delta < \frac{1}{4}$ and $u'_{a_q} + u'_{b_q} + u'_{c_q} \ge 1 - 4\delta > \frac{3}{4}$ force some $u'_i \in [\frac{1}{4}, \frac{3}{4}]$ on UNSAT instances, yielding $V(u', v') - S(u')^2 \ge \frac{1}{2} \cdot 25 \cdot \frac{3}{16} = \frac{75}{32} > 1$, contradiction. Airtight.
- **§2 Lemma 3 (6-Copy $\{0, 1\}$ Encoding & Stability, L79–101):**
  - Copy-sum rows ($\binom{6}{3} = 20$): for distinct $a, b$, choosing 2-set $U \subset [6] \setminus \{a, b\}$ gives $S_b - S_a \le 2\eta$, hence $|6S_a - 1| \le 10\eta \implies |S_a - \frac{1}{6}| \le 2\eta$.
  - Twin-equality rows ($6R$): $z^{(a)}_j - z^{(a+1)}_j + S_{a+1} + S_{a+2} + S_{a+3} \le \frac{1}{2} + \eta$ gives $z^{(a)}_j - z^{(a+1)}_j \le 7\eta$; forward and cyclic-backward telescoping over $\le 5$ steps give $|z^{(a)}_j - z^{(1)}_j| \le 35\eta$.
  - Constraint rows: $r(c) \cdot \mathbf{z} = 3S_1 + c \cdot z + \sum_{j=1}^R \sum_{a=1}^{c_j+3}(z^{(a)}_j - z_j) \ge \frac{1}{2} - (6 + 210 R)\eta + c \cdot z$, so convex combination $(1-s)r(c^{(0)}) + s r(c^{(1)}) \le \frac{1}{2} + \eta$ forces $((1-s)c^{(0)} + s c^{(1)})\cdot z \le (7 + 210 R)\eta$. Converse exact. Airtight.
- **§3–§4 Binary Ladders, Square Padding, & Error Chain (L105–176):**
  - Parameters $L = \lceil \log_2(2W^2) \rceil$, $K = n + \binom{n}{2} \ge n + 1$ ($n \ge 2$), $M = L + \lceil \log_2(24K) \rceil + 2 > L$, $w_0^* = \frac{1}{24 \cdot 2^M}$ satisfy $K \cdot 2^{L+1} w_0^* \le \frac{1}{1152} < \frac{1}{12}$, so slack $\sigma > 0$ on SAT instances.
  - All coefficients in (1)–(4) lie in $\{-3, \dots, 3\}$ (even with repeated literals in clauses); all integer magnitudes in (5) are $< W^2 < 2^L$, and variable sets of $\mathrm{bin}_S$ and $\mathrm{bin}_{W w_0}$ are disjoint, so all 3 parametric rows have entries in $\{-1, 0, 1\}$.
  - Duplicate-column padding ($N - 6R > 0$ copies of column $0$ in both $M_0, M_1$) preserves $v_1^*(A_\phi)$ identically.
  - UNSAT error chain verified step by step: $\tau_0 = (7 + 210 R)\eta^* \le \frac{1}{2} w_0^*$, anchor $|d_0 - \frac{1}{24}| \le \frac{1}{2}\tau_0 \le \tau_0$, halving ladder induction $|d_\ell - \frac{1}{24 \cdot 2^\ell}| \le \tau_0$, $w_0 \ge \frac{1}{48 \cdot 2^M}$, $|d_{M-\ell} - 2^\ell w_0| \le 2^{\ell+1}\tau_0$, doubling ladder induction $|a_\ell - 2^\ell a_0| \le (2^\ell - 1)\tau_0 < 2^\ell \tau_0$, parametric row error $\le \tau_0 + \max(n + 2, K) 2^{L+1}\tau_0 \le (K + 1)2^{L+2}\tau_0$ (using $n + 2 \le K + 1$ for $n \ge 2$), and dividing by $w_0$ yields $\le 192(K+1)2^{L+M}\tau_0 = \frac{1}{1000 W^2} = \delta$.
  - Strict separation $v_1^* \le \frac{1}{2}$ (SAT) vs $v_1^* > \frac{1}{2} + \eta^*$ (UNSAT) separates at $\epsilon = \eta^*/2 = 2^{-O(r)}$ (and under multiplicative $(1 + \eta^*/4)$-approximation as well). Completely airtight.

---

## 3. Verification Script Audit (`verify.py`) — PASS

- **Execution:** Directly ran `.venv/bin/python -B -W error -u targets/hansen-0806.4344-nxkxn-minmax/verify.py` $\to$ exited `0`, `PASS`.
- **Exactness / AST Audit:** Directly parsed AST of all 424 lines: `floats: []`, `truediv: []`, `float_calls: []` (script also self-asserts zero `ast.Div`, `ast.Pow`, `float`, `complex`).
- **Coverage:** Verifies Lemma 1 across 2,000 exact `Fraction` pairs and 300 exact vectors ($n \in \{2, 4, 6\}$), Corollary 2 constants, perturbed Lemma 3 stability with exact `Fraction`s, full square $N \times N$ $\{0, 1\}$ matrix construction `build_game` on concrete 3-SAT instances (checking exact entry domain, row/column dimensions, and $\eta^*$ identities), and exact `Fraction` verification of $((1 - s)M_0 + s M_1)\mathbf{z} \le \frac{1}{2}\mathbf{1}$ on SAT witnesses.

---

## 4. Independent Adversarial Literature & Prior-Art Audit (2008–2026) — CLEAR

Spawned dedicated Flash helper `@hansen-lit` (now killed) and directly cross-checked primary sources (`0806.4344.src`, `2610.20422.src`, `1611.06134.src`, `2001.05196.src`, `2301.02129.src`) and web metadata:
- **No prior art found (2008–2026)** proving NP-hardness of approximating the minmax/TME value of an $n \times 2 \times n$ $0$–$1$ game within $2^{-\mathrm{poly}(n)}$ (or ruling out $(n \log(1/\epsilon))^{O(k)}$ at $k = 2$).
- **Key prior/adjacent works verified distinct:**
  - **Hansen (`doi:10.1007/s00224-018-9887-9`, SAGT 2017 / *TOCS* 63(7):1554–1571, 2019):** Proves **$\exists\mathbb{R}$-completeness** of deciding exact minmax values in multi-player games ($n \ge 3$). Crucially, by `2610.20422` §3.3 (guessing the inner LP basis of size $\le N$ yields a univariate rational optimization in $s \in [0, 1]$), deciding $v_1^* \le \alpha$ for $n \times 2 \times n$ (and any constant-$k$ $n \times k \times n$) games lies in **$\mathsf{NP}$**, so Hansen's $\exists\mathbb{R}$-completeness theorem cannot apply to $k = 2$ (unless $\mathsf{NP} = \exists\mathbb{R}$) and must use growing strategy spaces for both bullies.
  - **Borgs et al. (STOC 2008 / *GEB* 2010) & Eickmeyer–Hansen–Verbin (SAGT 2012):** Prove inapproximability for $n \times n \times n$ (growing strategies for all players), not $n \times 2 \times n$.
  - **Team-maxmin literature (`1611.06134`, `1711.06930`, `2301.02129`, `2502.08519`, von Stengel–Koller 1997):** Extensive-form trees, CLS/PPAD Nash equilibria, or support-enumeration heuristics — no normal-form $n \times 2 \times n$ $0$–$1$ TME hardness.
  - **Boveroux–Carvalho–Lodi–Louveaux (`arXiv:2610.20422v1`, Oct 2026, directly inspected):** Parametric constraint-matrix LPs via Matsui (1996); zero overlap with zero-sum games, minmax values, or $\{0, 1\}$ matrices.
- **Honest Residuals (for Gate 3 `@watch-2`):**
  - Paywalled VoRs not directly read: Hansen 2019 *TOCS* (`10.1007/s00224-018-9887-9`) & SAGT 2017 (`10.1007/978-3-319-66700-3_10`; `pure.au.dk` returned HTTP 403), Borgs et al. *GEB* 2010 (`10.1016/j.geb.2009.04.016`), EHV 2012 (`10.1007/978-3-642-33996-7_9`; ECCC TR12-025 maintenance page), HMS SAGT 2010 (`10.1007/978-3-642-16170-4_18`), BHM SAGT 2023, Li et al. 2024 survey, Zeng et al. 2025, Laraki–Lasserre 2012, Melissourgos 2019 thesis.
  - API rate limits: OpenAlex `429` (shared-IP daily budget exhausted: `W1769087895` 39 citers [previously swept `36/36` in Step-0], `W2891099160` 14 citers, `W2078340238` Matsui 1996 176 citers, `W7161922379` `2610.20422` 3 citers); Semantic Scholar `429` on `ARXIV:0806.4344` & `ARXIV:2610.20422`; OpenCitations v2 `400` on `2610.20422`; DBLP `202`.
