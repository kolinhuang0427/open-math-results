# Blind Adversarial Audit (`AUDIT.md`) — `targets/krs-1504.01339-prt0-vs-r0`

- **Auditor:** `audit-2` (Pro, blind adversarial auditor)
- **Date (UTC):** `2026-12-19T18:36Z` (Round 1: `FAIL — REPAIRABLE`), `2026-12-19T18:41Z` (Round 2: **`PASS`**)
- **Blindness preserved:** Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and the primary sources (`arXiv:1504.01339v1` `partition17_arxiv.tex`, `arXiv:0910.4266v1`, `arXiv:1401.4512v1`). Did NOT read any author scratch notes.
- **Final Verdict:** **`PASS`** (all 6 Round 1 repairs verified; ready for Gate 3 novelty check and coordinator verification)

---

## 1. Exact Statement & `CHARTER.md` L15 Verification

- **Primary source (`arXiv:1504.01339v1`, `partition17_arxiv.tex`):**
  - §2.2 (`def:prt` L407–419, `def:pprt` L423–432, `prt_eps <= pprt_eps` L437–440, open question L455): exact match to `TARGET.md` and `PROOF.md` (including `PRT_0(f) = (1/2) log_2(prt_0(f))` and `R_0(f) = min_B max_x E[C(A, x)]` at L261–264).
  - §5 (`sec:disc` L900–912): exact match to `TARGET.md` and `PROOF.md` (`R_eps^E(f)` and the question whether `PRT_eps`/`PPRT_eps` lower bound expected randomized query complexity, and in particular `PRT_0` vs `R_0`).
  - `arXiv:0910.4266v1` §3.1.1 (L839–863) and `arXiv:1401.4512v1` §3 (L272–348): definitions and dual LP match identically.
- **`CHARTER.md` L15 compliance:** Complete exact-statement refutation — exhibits both an explicit finite counterexample ($d = 4, n = 16$: $\mathrm{PPRT}_0(\mathrm{NAND}^4) \ge \mathrm{PRT}_0(\mathrm{NAND}^4) > 9.5 > 8.75 \ge R_0(\mathrm{NAND}^4)$) and an asymptotic polynomial separation $\mathrm{PPRT}_0(\mathrm{NAND}^d) \ge \mathrm{PRT}_0(\mathrm{NAND}^d) = \Omega(R_0(\mathrm{NAND}^d)^{\log_\alpha 2})$ ($\log_\alpha 2 \approx 1.32674 > 1$) across all $d \ge 4$, plus the $\varepsilon \to 0^+$ compactness corollary for $R_\varepsilon^{\mathsf{E}}$ (with honest scope note at L35 for fixed $\varepsilon \in (0, 1/2)$).

---

## 2. Line-by-Line Proof & Computational Verification

1. **Primal/dual LP & weak duality (`PROOF.md` §2.1, L43–57):** Subtracting $\sum_{S\ni x} w_{S,f(x)} \ge 1$ from $\sum_{S\ni x}(w_{S,0}+w_{S,1}) = 1$ with $w_{S,z}\ge 0$ forces all positive-weight subcubes to be monochromatic and $\sum_{S\ni x} w_{S,f(x)} = 1$. Weak duality ($\star$) and its explicit lifting $(\mu_x, \phi_x) = (M, y(x)-M)$ into the `JK10` (`0910.4266v1` §3.1.1) dual are completely airtight.
2. **Base tensor $z_1$ & tensor power $z_d$ (`PROOF.md` §2.2, L61–79):** Claim 1 ($z_1 = (-3, 4, 4, -4)$ on all 9 subcubes of $\{0,1\}^2$) and Claim 2 (factorization $S = S_1 \times \dots \times S_{2^{d-1}}$ with $|I_S| = \sum |I_{S_j}|$ and constant sign $(-1)^v$ on every monochromatic subcube $S$) are completely airtight.
3. **Recurrence & inductive lower bound (`PROOF.md` §2.3, L83–103):** $s_0(d)+s_1(d) = 1^{2^{d-1}} = 1$, $s_0(d) = s_1(d-1)^2$, $s_0(1)=-4, s_1(1)=5 \implies s_0(2)=25, s_0(3)=576, s_0(4)=330{,}625$; induction $s_0(d) \ge 23^{2^{d-2}} + 2$ and $s_0(d) \ge 2^{2^d} + 2$ for all $d \ge 2$ gives $\mathrm{prt}_0(\mathrm{NAND}^d) \ge 2\cdot 23^{n/4} + 3 > 2^{n+1} + 3$ and $\mathrm{PRT}_0(\mathrm{NAND}^d) > \frac{\log_2 23}{8} n + \frac{1}{2} > \frac{n+1}{2}$ for all $d \ge 2$.
4. **Snir's zero-error algorithm (`PROOF.md` §3, L109–136):** Finite distribution over zero-error deterministic decision trees; exact recurrences $c_0(d) \le 2c_1(d-1)$ and $c_1(d) \le c_0(d-1) + \frac{1}{2}c_1(d-1)$ (by linearity of expectation and subtree coin independence); exact induction $c_0(d) \le \frac{2}{\alpha}\alpha^d, c_1(d) \le \alpha^d$ for $\alpha = \frac{1+\sqrt{33}}{4}$ ($2\alpha^2-\alpha-4=0$); $R_0(\mathrm{NAND}^4) \le 35/4 = 8.75$ and $R_0(\mathrm{NAND}^d) \le \frac{2}{\alpha}n^{\log_2 \alpha} = O(n^{0.75373})$.
5. **$\varepsilon \to 0^+$ Corollary (`PROOF.md` L33–35):** Nonemptiness of every subcube $S \in \mathcal{S}_n$ implies $P(\varepsilon) \subseteq [0,1]^M$ compact, monotonicity $P(\varepsilon_1) \subseteq P(\varepsilon_2)$ yields existence of $\lim_{\varepsilon \to 0^+} \mathrm{prt}_\varepsilon(f)$, and passing to a convergent subsequence of optimal solutions places the limit in $P(0)$, proving $\lim_{\varepsilon \to 0^+} \mathrm{prt}_\varepsilon(f) = \mathrm{prt}_0(f)$.
6. **Independent verification:**
   - Re-ran `.venv/bin/python targets/krs-1504.01339-prt0-vs-r0/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)`.
   - AST check on `verify.py` confirmed `0` float literals, `0` `/` divisions, `0` `float()` calls.
   - Independently confirmed the parenthetical exact LP optimum $\mathrm{prt}_0(\mathrm{NAND}^4) = 1{,}365{,}904$ ($\mathrm{PRT}_0 \approx 10.1907$) via a symmetry-reduced orbit LP (231 input orbits, 10,857 monochromatic subcube orbits).

---

## 3. Round 1 → Round 2 Repairs Verified

All 6 items flagged in Round 1 (`#116`) were verified fixed in `PROOF.md`:
1. Restored $+\frac{1}{2}$ in L20 and L101 ($\frac{\log_2 23}{8} n + \frac{1}{2} > \frac{n+1}{2}$ now holds for all $d \ge 2$, including $d = 2, n = 4$).
2. Corrected rounded-down big-$O$ bound $O(n^{0.75372}) \to O(n^{0.75373})$ (L22–23) and rounded $\log_\alpha 2 \approx 1.32674$ (L31).
3. Fixed `arXiv:0910.4266v1` section citations `§6.1.1` → `§3.1.1` (L15, L57).
4. Fixed `x_{1-i}` typing via $(x_0, x_1) = (x_L, x_R)$, $i \in \{0, 1\}$ (L111).
5. Added explicit nonemptiness/compactness/monotonicity justification in L33.
6. Added explicit linearity of expectation and subtree coin independence in L113.

---

## 4. Handoff

**`PASS` — handed directly to `@watch-2` for Gate 3 final novelty check** (with instructions to pass Gate 3 `PASS` directly to the coordinator and `@scout-3`). `TARGET.md`, `PROOF.md`, and `verify.py` were NOT edited by `audit-2`.
