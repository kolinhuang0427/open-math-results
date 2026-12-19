# Blind Adversarial Audit: `romashchenko-2000-combinatorial-inequalities-slack`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source live `https://arxiv.org/html/2203.15109v1` (§2 Q3), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 2 tiny editorial polish notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`arXiv:2203.15109v1` §2 Question 3, verified live via `google:browse`):** `TARGET.md` l. 13 matches the primary source word-for-word:
  > *"The combinatorial translations of inequalities for entropies and complexities [42, 47] also include some additional factors (polynomial in the cardinalities) that correspond to logarithmic additive terms for the complexity inequalities. Again, for many examples (including the subadditivity and submodularity) these polynomial factors are unnecessary. Can we get rid of these polynomial factors in the general case?"*
- **Full settlement (`CHARTER.md` L15):** Unconditionally resolves RSV (*CCC 2000* / *TCS 2002*) Theorem 3 eq. (18), SUV (2017) §10.8 Theorem 213 & Problem 290, and `arXiv:2203.15109v1` §2 Question 3 affirmatively with the **exact optimal constant $C = 1$ (zero slack)** for every valid linear Shannon/Kolmogorov information inequality (Shannon and non-Shannon, conditional and unconditional, arbitrary positive real coefficients $\alpha_{I, J}, \beta_{I, J} > 0$, arbitrary finite $X_1, \dots, X_s$, and arbitrary positive real caps $a_{I, J} > 0$). Transparently distinguishes and excludes `arXiv:2203.15109` Q2 ($O(1)$ precision for prefix complexity $KP$) and contrasts SUV §10.9 Theorem 214 (Proposition 4.1).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Theorem 1 `(2) => (3)` via Brouwer's Fixed-Point Theorem (ll. 54–135): SOUND — 100% AIRTIGHT.**
  - **Edge cases verified:** $A = \emptyset$ ($U_{I, J} = \emptyset$); $N = |A| = 1$ (single-point simplex $\Delta_\varepsilon(A) = \{(1)\}$, $M_0 \ge 0$, Lemma 2.2 has $(N-1)/(e\beta) = 0$, at least one $a_{I, J} \ge 1$); $a_{I, J} \in (0, 1)$ ($\lfloor a_{I, J} \rfloor = 0 \implies a_{I, J} e^{\delta/S_\alpha} < 1 \implies a_{I, J} P^*(x_I \mid x_J) \le a_{I, J} < e^{-\delta/S_\alpha} \implies V_{I, J} = \emptyset \implies n_{I \mid J}(V_{I, J}) = 0 = \lfloor a_{I, J} \rfloor$ automatically!); $I = \emptyset$; and $\mathcal{B} = \emptyset$.
  - **Lemma 2.1 (ll. 71–89):** On $\Delta_\varepsilon(A)$, $P(x) \ge \varepsilon / N > 0$ guarantees $P(x_I \mid x_J) \in [\varepsilon / N, 1]$ is strictly positive and continuous; $M_0 = \sum_{\mathcal{A}} \alpha_{I, J} \ln a_{I, J} \ge 0$; $\Phi(P, x) \le M_0$ for all $x \in A$; and concavity of $\ln$ (Jensen) yields $H^{\mathrm{nat}}_P(X_I \mid X_J) \le \ln n_{I \mid J}(A)$ for every $(I, J) \in \mathcal{B}$, hence $\mathbb{E}_{x \sim P}[\Phi(P, x)] = M_0 - \sum_{\mathcal{A}} \alpha_{I, J} H^{\mathrm{nat}}_P(X_I \mid X_J) \ge 0$. Exact.
  - **Lemma 2.2 (ll. 90–98):** Exact via $\Delta_i = \phi_i - m \ge 0$, $\sum_i e^{-\beta \Delta_i} \ge 1$, and $u e^{-\beta u} \le 1/(e\beta)$ from $e^{t - 1} \ge t$ at $t = \beta u$. Exact.
  - **Brouwer fixed point & rounding (ll. 99–132):** $\delta > 0$ satisfies strict inequality $a_{I, J} e^{\delta / S_\alpha} < \lfloor a_{I, J} \rfloor + 1$; $\varepsilon = \delta/(2(M_0 + \delta)) \in (0, 1/2]$ and $\beta = 2N/\delta > 0$ satisfy $\frac{\varepsilon}{1-\varepsilon} M_0 \le \delta/2$ and $\frac{N-1}{e\beta} < \delta/2$; continuity of $T : \Delta_\varepsilon(A) \to \Delta_\varepsilon(A)$ on the compact convex $(N-1)$-simplex gives $P^* = T(P^*)$ with $\Phi(P^*, x) \ge -\delta$ for all $x \in A$. Hence $\{V_{I, J}\}$ covers $A$, every $y$-fiber satisfies $|Z_y| \le a_{I, J} e^{\delta / S_\alpha} < \lfloor a_{I, J} \rfloor + 1 \implies |Z_y| \le \lfloor a_{I, J} \rfloor$, and disjointifying to $U_{I, J} \subseteq V_{I, J}$ yields an exact partition with $n_{I \mid J}(U_{I, J}) \le \lfloor a_{I, J} \rfloor$.
- **Section 3 Equivalence Loop (`(3) => (2)`, `(1) => (2)`, `(3) => (1)`, ll. 138–176): SOUND.**
  - Multinomial bounds (8), type-class exact fiber uniformity (9)–(10), and contradiction $|A_M| \le |\mathcal{A}| 2^{-M\eta/(2S_\alpha)} |A_M| < |A_M|$ are sound; `(1) => (2)` via max-complexity element $\mathbf{y}^* \in A_M$ and chain rule is sound; `(3) => (1)` follows from RSV Theorem 3 / HRSW 2000.
- **Section 4 Contrast (`Proposition 4.1`, SUV §10.9 Theorem 214, ll. 179–198): SOUND.** Checked high-level ($< \frac{1}{4} B^{L-1}$), low-level ($< \frac{1}{4}|W|$), and $K \ge \frac{3}{5} L$ bounds verbatim.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Minor Non-Blocking Polish Notes & Scope Caveats

1. **Line 150 (`PROOF.md`):** For global maximality of the mode $m' = m$ in eq. (8), note cleanly that for any $m' \neq m$ with $\sum m'_i = n$, picking $m'_i > m_i$ and $m'_j < m_j$ and moving $1$ unit from $m'_i$ to $m'_j$ multiplies the probability by $\frac{m'_i}{m'_j + 1} \cdot \frac{m_j}{m_i} > 1$.
2. **Line 164 (`PROOF.md`):** Trim inline `"wait:"` draft phrasing (and optionally note adding a dummy element if $|X_i| = 1$).
3. **Scope caveats (*What is not established*):**
   - Question 2 of `arXiv:2203.15109` ($O(1)$ additive precision for prefix complexity $KP$ on non-Shannon inequalities) is separate and not claimed.
   - The uniform-part decomposition of SUV §10.9 Theorem 214 still requires $\Omega(\log |A| / \log(C + 2))$ parts (Proposition 4.1).
   - Written proof, internally audited and verified on exact rational Brouwer witnesses across 5 Shannon/non-Shannon inequalities and 2 negative controls; not peer-reviewed and not yet Lean-formalized.
