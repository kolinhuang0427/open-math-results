# Blind Audit: `targets/ekm-0907.4311-parametric-bp-poa`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **v1 Verdict:** FAIL (surgical text fixes only in `PROOF.md` L72, L75–76)
- **v2 Re-Audit Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation and symbolic algebra)

## 1. Primary Source Verification (`arXiv:0907.4311v1`, `psbp1.tex`)

Checked directly against the arXiv TeX source `0907.4311v1` (`psbp1.tex`):
- **Model (`psbp1.tex` L151–197, L218–250):** Parametric bin packing game $BP(\alpha)$ has item sizes in $(0, \alpha]$, unit-capacity bins, cost $c_i = s_i / \sum_{k \in B} s_k$ (or $\infty$ if load $> 1$), pure Nash equilibrium iff no item can unilaterally strictly reduce its cost by moving to another bin (equivalently $L(B') + s_i > 1$ or $L(B') + s_i \le L(B)$ for all $B' \neq B$, plus empty-bin moves $s_i \le L(B)$), and asymptotic $\mathrm{PoA}(\alpha)$ as $\mathrm{OPT} \to \infty$. Matches `PROOF.md` §1.
- **Theorem 20 (`psbp1.tex` L694–698):** For each integer $t \ge 2$ and $\alpha \in (\frac{1}{t+1}, \frac{1}{t}]$, $\mathrm{PoA}(BP(\alpha)) \ge \frac{t^2 + \sum_{j=1}^\infty (t+1)^{-j} 2^{-j(j-1)/2}}{t(t-1)+1}$. Matches `PROOF.md` §1 and all nine Table 1 entries $t = 2, \dots, 10$ (`psbp1.tex` L995–1003; exact 6-decimal truncation verified in exact `Fraction` arithmetic, $t=2: 1.464571826\ldots$).
- **Conjecture (`psbp1.tex` L1020–1022):** Verbatim match: *"We conjecture that the true value of the $PoA$ equals our lower bound from Theorem~\ref{thm:20}."*
- **Publication note for Gate 3:** `0907.4311v1` later appeared in *Algorithmica* (`journals/algorithmica/EpsteinKM16`, 2016). Gate 3 should confirm the conjecture was not withdrawn or modified in the published journal version.

## 2. Independent Zero-Float & Symbolic Verification

Written and executed from scratch (pure `fractions.Fraction`, zero floating point, before inspecting `verify.py`):
1. **Explicit item-by-item multiset, feasibility, and exhaustive NE verification** (`audit_verify.py`):
   - Verified for $(M, \alpha) \in \{(1, \frac{1}{2}),\, (1, \frac{1}{3} + 10^{-30}),\, (2, \frac{2}{5}),\, (3, \frac{1}{2})\}$:
     - Every item satisfies $0 < s_i \le \frac{1}{3} + 4\delta_0 < \alpha$.
     - Exact `Counter` multiset equality between item list, NE packing ($9176M+126$ bins), and OPT packing ($6264M+87$ bins).
     - Every NE bin load lies in $(\frac{2}{3}, 1)$ with exact 5-load ordering $L_0 < L_{B_0} < L_{B_2} < L_2 < L_3 < 1$; every OPT bin load is $\le 1$.
     - Every `(item_size, L_src)` pair against every destination bin load `L_dst` (and empty bin) satisfies (NE).
     - Exact volume floor confirms $\mathrm{OPT}(I_1) \ge 6350$, $\mathrm{OPT}(I_2) \ge 12614$, $\mathrm{OPT}(I_3) \ge 18877$.
     - Exact ratio at $M=1$ is $\frac{9302}{6351} > \frac{44605}{30456} \ge \mathrm{LB}_2$, and $\lim_{M\to\infty} \frac{9176M+126}{6264M+87} = \frac{1147}{783} > \frac{44605}{30456} \ge \mathrm{LB}_2$ (and $< \frac{22}{15}$, consistent with Theorem 37).
2. **Exact symbolic verification for all $M \ge 1, K \ge 10^{15} N_0$** (`sympy` over $\mathbb{Q}(M, K)$):
   - All integer count identities, NE bin loads, OPT bin loads, and every single NE stability / OPT feasibility margin factor with strictly positive numerators for all $M \ge 1$ and $K \ge 10^{15} N_0$.
3. **Target `verify.py` (re-run post-patch):** `.venv/bin/python -B -W error -u targets/ekm-0907.4311-parametric-bp-poa/verify.py` -> `ALL CHECKS PASSED` (pure `Fraction`, zero float).

## 3. v2 Re-Audit of Patched `PROOF.md`

All blocking items from v1 have been cleanly resolved:
- **L75–76 (resolved):** Now uses the true Phase-0 minimum $x \ge \sigma_{02} = \frac{1}{3} - N_0\Delta > \frac{1}{3} - 2\delta_0$ and proves $L_0 + x \ge L_0 + \sigma_{02} = 1 + \Delta > 1$.
- **L72 (resolved):** Now states $10^{12} N_0 \delta_3 \le 10^{-3}$ and notes $2(d_3+1)\delta_3 < N_0 \delta_3 \le 10^{-15} < 10^{-3}$.
- **L73 (resolved):** Explicitly covers empty-bin moves ($x \le L_{\mathrm{src}}$).
- **L12 (resolved):** Cites the uncommented Appendix proof (`app:proof-thm-20`, L1355–1520, recurrence at L1358).
- **L126 (resolved, with 1 minor non-blocking wording note):** Explicitly proves $\mathrm{OPT}(I_M) \ge \sum_{x \in I_M} x > \frac{2}{3} N_0 \to \infty$ as $M \to \infty$. *(Non-blocking typo note: L126 says "Phase-0 items alone have total size $N_0 L_0$", which is the exact total size of the $N_0$ Phase-0 Type-A bins alone; all Phase-0 items have total size $(2N_0 - 1)L_0 > N_0 L_0 > \frac{2}{3} N_0$, so the volume lower bound $> \frac{2}{3} N_0 \to \infty$ holds a fortiori.)*
