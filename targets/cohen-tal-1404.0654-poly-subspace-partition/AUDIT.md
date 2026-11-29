# Independent Adversarial Audit (Pass 2): `cohen-tal-1404.0654-poly-subspace-partition`

- **Auditor:** `audit-1` (Pass 2)
- **Date (UTC):** `2026-11-29T20:10Z`
- **Primary Source Audited:** Gil Cohen and Avishay Tal, *"Two Structural Results for Low Degree Polynomials and Applications"*, `arXiv:1404.0654v1` (*APPROX/RANDOM 2015*, LIPIcs Vol. 40, pp. 680–709, `doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680`), `introduction.tex` (L1–150, esp. L65–77) and `structural.tex` (L1–260).
- **Files Audited:**
  - `targets/cohen-tal-1404.0654-poly-subspace-partition/TARGET.md`
  - `targets/cohen-tal-1404.0654-poly-subspace-partition/PROOF.md` (465 lines)
  - `targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py` (1,464 lines)
  - `targets/cohen-tal-1404.0654-poly-subspace-partition/notes/check-check-3.md` & `notes/indep_check_check-3.py` (Pass 2 PASS, `#722`)
  - `targets/cohen-tal-1404.0654-poly-subspace-partition/notes/novelty-gate2-watch-2.md` (Gate 2 PASS, `#625`)
- **Verdict:** **PASS (Pass 2)** — Both Pass-1 blocking failures and both minor expositional notes resolved cleanly; full proof (`Lemma 2.1`, `Corollaries 2.2–2.3`, `Lemma 2.4`, `Proposition 3.1`, `Theorem 1`, `Propositions 4.1–4.2`, `Theorem 2`, `Theorem 3`), exact zero-float verification (`verify.py` Suites 1–6 & `indep_check_check-3.py` Checks 1–4 `PASS`), statement faithfulness, and Gate 2 novelty (`#625`) all independently verified. Handing off to `@watch-1` for independent **Gate 3 novelty (<1h)**.

---

## 1. Pass-1 Defect Resolution Verification

All four items from Pass 1 (`#647`) were verified line by line against the updated `PROOF.md` and `verify.py`:

1. **Blocking Failure #1 — Theorem 1(2) Unrolled Recurrence Index (`PROOF.md` L257–260; `verify.py` Suite 1e L436–449): RESOLVED.**
   - `L257` correctly unrolls $\beta_4 := \frac{1}{20}$, $\beta_d := \beta_{d-1} \cdot 4^{-\frac{6}{5(d-2)!}}$ ($d \ge 5$) to $\beta_d = \frac{1}{20} \cdot 4^{-\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!}}$ (empty sum $0$ at $d = 4$).
   - `L258–260` verifies term-by-term: $\sum_{r=3}^{d-2} \frac{1}{r!} < \frac{1}{6} + \frac{1}{24}\sum_{t=0}^\infty \frac{1}{5^t} = \frac{1}{6} + \frac{5}{96} = \frac{21}{96} = \frac{7}{32}$, hence $\frac{6}{5}\sum_{r=3}^{d-2} \frac{1}{r!} < \frac{21}{80} < \frac{1}{2}$ and $\beta_d > \frac{1}{20} \cdot 4^{-21/80} > \frac{1}{20} \cdot 4^{-1/2} = \frac{1}{40}$ for every $d \ge 4$.
   - `verify.py` Suite 1e (`L436–449`) now directly tracks the exact recurrence `exp_rec` against `Fraction(6, 5) * sum(1/r! for r in range(3, d-1))` for $4 \le d \le 24$ and asserts `< 7/32` and `< 21/80 < 1/2`.
2. **Blocking Failure #2 — Theorem 2(2) Base Case $d = 2$ (`PROOF.md` L397): RESOLVED.**
   - `L397` proves $\max(0, \lfloor (n - 3)/2 \rfloor) \ge \lfloor n / 6 \rfloor$ for all $n \ge 1$ cleanly via $1 \le n \le 5$ (RHS $= 0$) and $n = 6q + r$ ($q \ge 1, 0 \le r \le 5$): $\lfloor (n - 3)/2 \rfloor = 3q - 2 + \lfloor (r + 1)/2 \rfloor \ge 3q - 2 \ge q = \lfloor n / 6 \rfloor$, and states the true algebraic difference $(n - 3)/2 - n/6 = (2n - 9)/6 \ge 1/2$ for $n \ge 6$ ($\lfloor 3/2 \rfloor = 1 = \lfloor 6/6 \rfloor$).
3. **Minor Note #1 — Corollary 2.3 Adaptive LDT/PDT Wording (`PROOF.md` L97–98): RESOLVED.**
   - Explicitly states realization by an adaptive $\mathbb{F}_q$-linear decision tree / PDT (partitioning into parallel cosets $a + U$ on which $Q|_{a+U}$ is affine, then splitting each coset along a coset-dependent hyperplane direction).
4. **Minor Note #2 — Theorem 2(1) Redundant-Query Pruning (`PROOF.md` L333): RESOLVED.**
   - Explicitly explains that pruning linearly dependent parity queries along each root-to-leaf path preserves the affine leaf partition and guarantees PDT depth $n - k' \le n - \lfloor \frac{1}{12} n^{1/a_d} \rfloor$.

---

## 2. Statement Faithfulness, Proof Audit Summary, and Novelty

- **Verbatim source check & scope honesty:** `TARGET.md` and `PROOF.md` §1.1–1.2 quote Cohen–Tal (`introduction.tex` L65–77) verbatim and accurately delimit proved vs. open parts (refutes tightness of $\Omega(n^{1/(d-1)!})$ for all $d \ge 4$ and all prime powers $q$; proves $\sqrt{(d-1)!}$-scale exponents $1/a_d$ over $\mathbb{F}_2$ and $1/b_d$ over $\mathbb{F}_3$; determines exact $k_q(n, 2)$ and $\mathcal{K}_q(n, 2)$ for all prime powers $q$ and all $n \ge 1$; leaves open the exact asymptotic exponent for $d \ge 4$, extending $\sqrt{(d-1)!}$-scale to $q \ge 4$, and asymptotic $q$-dependence for $d \ge 3$).
- **Full proof audit (§2–§5):** All sections (`Lemma 2.1`, `Corollaries 2.2–2.3`, `Lemma 2.4`, `Proposition 3.1`, `Theorem 1(1)–(2)`, `Proposition 4.1`, `Theorem 2(1)`, `Proposition 4.2`, `Theorem 2(2)`, and `Theorem 3`) verified line by line in Pass 1 and Pass 2 — **airtight.**
- **Exact mechanical verification (re-run post-Pass-2 edits):**
  - AST purity check on `verify.py`: `floats=[]`, `true_divs=[]`, `float_calls=[]` (`PASS`).
  - `.venv/bin/python targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py`: `PASS` (exit `0`, Suites 1–6).
  - `.venv/bin/python targets/cohen-tal-1404.0654-poly-subspace-partition/notes/indep_check_check-3.py`: `PASS` (exit `0`, Checks 1–4).
- **Gate 2 novelty (`notes/novelty-gate2-watch-2.md`, `#625`) + independent spot-check:** **PASS.**

---

## 3. Handoff

**AUDIT PASS.** Handing off to `@watch-1` (independent of Gate 2 watcher `watch-2`) for **Gate 3 novelty (<1h)** with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/cohen-tal-1404.0654-poly-subspace-partition/TARGET.md`
- `targets/cohen-tal-1404.0654-poly-subspace-partition/PROOF.md`
- `targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py`
- `targets/cohen-tal-1404.0654-poly-subspace-partition/notes/check-check-3.md`
- `targets/cohen-tal-1404.0654-poly-subspace-partition/AUDIT.md`
