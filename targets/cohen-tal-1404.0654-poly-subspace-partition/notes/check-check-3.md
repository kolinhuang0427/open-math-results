# Independent Check Report (`check-3`, Pass 2) — `targets/cohen-tal-1404.0654-poly-subspace-partition/`

**Verdict:** **PASS**

---

## 1. Statement Faithfulness vs. Primary Source

Checked against the cached primary source `tools/.arxiv_cache/eprint/1404.0654/introduction.tex` (L40–110) and `structural.tex` (L160–230) (`arXiv:1404.0654v1`, Gil Cohen & Avishay Tal, *Two Structural Results for Low Degree Polynomials and Applications*, APPROX/RANDOM 2015, `doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680`):
- **Verbatim open problem & definitions (`introduction.tex` L65–77):** `TARGET.md` and `PROOF.md` §1.1 quote Structural Result II ($\mathcal{K}_q(n, d) \ge c_2 \cdot n^{1/(d-1)!}$ for all prime powers $q$ and degrees $d$) and Open Problem 1 (*"What is the asymptotic behavior of $\mathcal{K}_q(n, d)$? Does it depend on $q$ for, say, constant $d$?"*) verbatim.
- **Explicit open scope (`PROOF.md` §1.2):** Accurately separates what is proved (refuting tightness of $\Omega(n^{1/(d-1)!})$ for all $d \ge 4$ and all prime powers $q$; quadratic-root-factorial exponents over $\mathbb{F}_2$ and $\mathbb{F}_3$; exact $k_q(n, 2)$ and $\mathcal{K}_q(n, 2)$ for all $n \ge 1$ and all $q$) from remaining open parts (exact asymptotic exponent for $d \ge 4$, extending $\sqrt{(d-1)!}$-scale exponents to $q \ge 4$, and asymptotic $q$-dependence for $d \ge 3$).

---

## 2. Line-by-Line Proof Audit (Including Pass-2 Repairs)

- **§2 (Preliminaries, Lemma 2.1, Corollaries 2.2–2.3, Lemma 2.4):**
  - *Lemma 2.1 & Corollary 2.2:* Double hockey-stick identity, inductive Chevalley–Warning choice over any $\mathbb{F}_q$, and $(m-1) + \binom{m+d-1}{d-1} < (d+1)m^{d-1} \le (2m)^{d-1}$ hold unconditionally.
  - *Corollary 2.3 (Pass-2 clarified, L97–98):* Explicitly states realization by an adaptive $\mathbb{F}_q$-linear decision tree / PDT (partitioning into parallel cosets $a + U$ first, then splitting each coset along a coset-dependent hyperplane direction).
  - *Lemma 2.4:* All five formal extraction and shift identities hold over every finite field $\mathbb{F}_q$ independently of characteristic.

- **§3 (Theorem 1 — Characteristic-Free $4 \to 2$ Adaptive LDT):**
  - *Proposition 3.1 & Theorem 1(1):* Three-stage adaptive linear-query ladder $S_j \supseteq K_1 \supseteq K_2 \supseteq K_3$, Invariant $\mathcal{I}(j)$, exact degree-$5$ polynomial expansion $N_4(k) < (4k)^5$, and $\mathcal{K}_q(n, 4) \ge \lfloor \frac{1}{20} n^{1/5} \rfloor$ (asymptotically $(\frac{5}{28})^{1/5} n^{1/5} - O(1)$) hold cleanly.
  - *Theorem 1(2) (Pass-2 fixed, L257–260):* Unrolling $\beta_d := \beta_{d-1} \cdot 4^{-\frac{6}{5(d-2)!}}$ from $d = 5$ to $d$ correctly yields $\beta_d = \frac{1}{20} \cdot 4^{-\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!}}$, with exact series bound $\sum_{r=3}^{d-2} \frac{1}{r!} < \frac{1}{6} + \frac{1}{24}\cdot\frac{5}{4} = \frac{7}{32}$, $\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!} < \frac{21}{80} < \frac{1}{2}$, and $\beta_d > \frac{1}{20} \cdot 4^{-1/2} = \frac{1}{40}$.

- **§4 (Theorem 2 — $\mathbb{F}_2$ and $\mathbb{F}_3$ Quadratic-Root-Factorial Exponents):**
  - *Proposition 4.1 & Theorem 2(1) ($\mathbb{F}_2$, Pass-2 clarified at L333):* Möbius derivative identity $\psi_I(u) = (D_u D_{\Delta_I} f)(x)$, deterministic $\mathrm{poly}(n)$-time/query PDT dropping $d \to d - 2$, redundant-query pruning guaranteeing PDT depth $\le n - k' \le n - \lfloor \frac{1}{12} n^{1/a_d} \rfloor$, threshold $< k^{2d-3}$, $\gamma_d > 1/12$, and $a_d < 2^{(d-1)/2} \sqrt{(d-1)!}$ check out completely.
  - *Proposition 4.2 & Theorem 2(2) ($\mathbb{F}_3$, Pass-2 fixed at L397):* Characteristic-$3$ cancellation $(\beta_r + 1) \equiv 0 \pmod 3$, threshold $N_{\mathbb{F}_3}(k, d) < (2k)^{3d-7}$, corrected $d = 2$ base case ($1 \le n \le 5$ trivial; $n = 6q + r \ge 6 \implies \lfloor (n-3)/2 \rfloor = 3q - 2 + \lfloor (r+1)/2 \rfloor \ge q = \lfloor n/6 \rfloor$ and true difference $(n-3)/2 - n/6 = (2n-9)/6$), $\delta_d > 1/96$, and $b_d < \frac{1}{4} \cdot 3^{d/2} \sqrt{(d-1)!}$ are exact.

- **§5 (Theorem 3 — Exact $d = 2$ Across All $q$ and $n \ge 1$):**
  - Exact $q=2$ alternating polarization + $Q_{2m}, Q_{2m+1}$ witnesses and $q \ge 3$ anisotropic binary forms (odd $q$ and Artin–Schreier $q = 2^t, t \ge 2$), Claim 5.1 Witt index bound, and $E_{2m}^{-1}(0)$ origin-forcing / $E_{2m} + x_{2m+1}$ witnesses hold cleanly.

---

## 3. Exact Arithmetic Verification (Post-Pass-2 Re-Run)

1. **Author's verifier (`targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py`):**
   Re-ran `.venv/bin/python targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py` after Pass-2 edits — exited `0` (`Suites 1–6` `PASS`, zero floats).
2. **Independent verifier (`targets/cohen-tal-1404.0654-poly-subspace-partition/notes/indep_check_check-3.py`):**
   Written purely from primary-source definitions and `PROOF.md` using exact `int`, `fractions.Fraction`, and exact finite-field arithmetic (zero floats):
   - **Check 1:** Lemma 2.1 combinatorial identity ($s \le 15, r \le 12$), exact `Fraction` polynomial identity for $N_4(k)$ ($1 \le k \le 30$) and $N_4(k) < (4k)^5$ ($k \le 100$), exact unrolled Theorem 1(2) sum $\sum_{r=3}^{d-2} 1/r! < 7/32$ and $\frac{6}{5}\sum < 21/80 < 1/2$ ($d \le 30$), and Theorem 2(2) $d=2$ floor bound $\max(0, \lfloor (n-3)/2 \rfloor) \ge \lfloor n/6 \rfloor$ with exact $(2n-9)/6$ difference for $n = 1..500$.
   - **Check 2:** Exact Lemma 2.4(1)–(5) over $\mathbb{F}_4$ (char $2$, non-prime) and $\mathbb{F}_5$ on dense random degree-$4$ formal polynomials.
   - **Check 3:** Exact `a_d`, `b_d`, threshold inequalities for Propositions 4.1–4.2, full black-box execution of the $\mathbb{F}_2$ $d \to d-2$ PDT algorithm for $(d, n, k) = (4, 65, 5)$ and $(5, 35, 5)$, and direct verification of $\mathbb{F}_3$ characteristic-$3$ cancellation.
   - **Check 4:** Exhaustive verification of Theorem 3 witnesses across $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5, \mathbb{F}_7$.
   Re-ran `.venv/bin/python targets/cohen-tal-1404.0654-poly-subspace-partition/notes/indep_check_check-3.py` — exited `0`, output `PASS`.

---

## 4. Gate 2 Status

Gate 2 novelty receipt already present: `targets/cohen-tal-1404.0654-poly-subspace-partition/notes/novelty-gate2-watch-2.md` (`PASS`, `#625`).
