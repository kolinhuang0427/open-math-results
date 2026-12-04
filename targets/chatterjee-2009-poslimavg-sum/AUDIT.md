# Adversarial Audit Report: `targets/chatterjee-2009-poslimavg-sum`

- **Auditor:** `audit-1` (Pro; Pass 1 conducted strictly blind without reading `notes/*`; Pass 2 re-audited revised `TARGET.md`, `PROOF.md`, `verify.py` after `@scout-3`'s repairs)
- **Date (UTC):** `2026-12-04`
- **Audited Files:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Source Verified Independently:**
  - K. Chatterjee, L. Doyen, and T. A. Henzinger, *"Probabilistic Weighted Automata"*, `arXiv:0909.1647v1` (`main.tex`, 9 Sep 2009): §2 Definitions (L493–625), §4.1 `LimAvg` positive-semantics lemma (L1622–1655), §4.3 Closure under sum (L1816–1950; verbatim open question at L1949: *"Whether `PosLimAvg` is closed under sum remains open."*). Also confirmed still open in *IST-2012-52-v1+1* (2012).

---

## Pass 2 Final Assessment: **`PASS`**

Every blocking error identified in Pass 1 has been rigorously resolved in the Pass 2 revision of `TARGET.md`, `PROOF.md`, and `verify.py`, with no new logical, probabilistic, or edge-case flaws introduced.

### Verification of Pass 1 Gap Repairs

1. **Gap 1 — Logical Reversal of Lemma 4 & False `s <= m` Claim (`PROOF.md` L125): RESOLVED.**
   - Replaced the invalid reverse invocation of Lemma 4 with a clean **forward-direction** construction using $K_{\mathrm{stab}} := m$: from any $u \in G^*$, pick any $z_1 \in C_a \in \mathcal{B}_a$ reachable in $s_1 \le m \le K_{\mathrm{stab}} d$ steps under $M_a$ and any $v \in C_a$ reachable from $z_1$ in $K_{\mathrm{stab}} d - s_1$ steps, yielding $(P_a^{K_{\mathrm{stab}} d})_{u, v} > 0$ and (by forward Lemma 4) $v \in \operatorname{supp}(P_a^\infty(u, \cdot))$; repeat from $v$ under $M_b$ to obtain $u' \in C_b$ with $(P_b^{K_{\mathrm{stab}} d})_{v, u'} > 0$ and $u' \in \operatorname{supp}(P_b^\infty(v, \cdot))$. Hence $(Q_{K_{\mathrm{stab}} d})_{u, u'} > 0$ and $u' \in \operatorname{supp}(Q_\infty(u, \cdot)) \subseteq G^*$. Appending $(a^{K_{\mathrm{stab}} d} b^{K_{\mathrm{stab}} d})^R$ inductively preserves $G^*$ with positive probability and achieves $M_0 \ge 2^{k_0 + 1}$.

2. **Gap 2 — Algebraic Factor-of-2 Error in Final Deficit Inequality (`PROOF.md` L143–151): RESOLVED.**
   - Restricted the asymptotic estimate cleanly to phase $q \ge 2$ (where $r' = \lceil (q-1)/2 \rceil + k_0$ is well-defined) and corrected the fractional deficit term to $\frac{2}{\min(r', r)}$, which rigorously dominates both Subcase 1 ($\frac{n_{q-1}}{r' N} + \frac{M_{q-1}}{r N} \le \frac{2}{\min(r', r)}$) and Subcase 2 ($\frac{n_{q-1} + (N - M_{q-1})}{\min(r', r) N} \le \frac{1}{\min(r', r)}$) and still converges to $0$ as $q \to \infty$.

3. **Gap 3 — Uniform Limit Positivity in Lemma 4 (`PROOF.md` L102–107): RESOLVED.**
   - Proved Lemma 4 cleanly for **all** $0 \le s \le n$ (eliminating the unnecessary $N_0 \le m^2$ restriction completely) via the cyclic limit theorem on the finite irreducible $p$-periodic BSCC $C$ ($p \mid d$): since $K' d - s \equiv n - s \pmod p$ and $(P_\sigma|_C^{n-s})_{z,v} > 0$, we have $\lim_{K' \to \infty} (P_\sigma|_C^{K' d - s})_{z, v} = p \cdot \pi_C(v) > 0$, whence letting $K' \to \infty$ in $(P_\sigma^{K' d})_{u, v} \ge (P_\sigma^s)_{u, z} (P_\sigma|_C^{K' d - s})_{z, v}$ yields $(P_\sigma^\infty)_{u, v} \ge (P_\sigma^s)_{u, z} \cdot p \cdot \pi_C(v) > 0$. Edge cases $s = 0$, $s = n$, and $|C| = 1$ all hold cleanly.

4. **Gap 4 — False `m^2 >> L_j` & Minor Edge-Case / Notation Bugs (`PROOF.md` L19, L67, L90, L117, L119, L144; `TARGET.md` L11; `verify.py` L179–221): RESOLVED.**
   - L144 removes the false `m^2 >> L_j` and derives $n_j - s_j \ge L_j$ directly from $s_j + L_j \le \frac{M_{j-1}}{r_j(\beta+1)} < M_{j-1} < n_j$.
   - L19 adds $M_0 = |w_0| \ge 1$; L67 fixes `v` to `u`; L90 explicitly defines the induced operator $\infty$-norm $\|M\|_\infty := \max_x \sum_y |M_{x,y}|$ and bounds $\|Q_j - Q_\infty\|_\infty \le 2 m^2 C_1 \lambda^K$; L117 heading corrected to $L_A^{>0}(w^*) \ge 1 > 0 = L_+(w^*)$; L119 specifies $C_h \ge 1 \implies T_r \ge 1$.
   - `TARGET.md` L11 corrected to `main.tex` line 1949; dead placeholder removed from `verify.py`.

---

## Independent Execution & AST Verification of `verify.py` (Pass 2)

- **Command:** `.venv/bin/python -u targets/chatterjee-2009-poslimavg-sum/verify.py` -> `EXIT=0` (`ALL CHECKS PASSED`: `CHECK 1 PASS`, `CHECK 2 PASS`, `CHECK 3 PASS`).
- **AST Exactness Check:** `{'floats': [], 'float_calls': [], 'divs': [(40, 'AugAssign')]}` — zero floats; line 40 `/=` operates exclusively on exact `fractions.Fraction`.

---

## Final Verdict

**`PASS`**
