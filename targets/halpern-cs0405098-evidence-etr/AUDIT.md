# Adversarial Audit Report: `targets/halpern-cs0405098-evidence-etr`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 2 — final)
- **Target:** Joseph Y. Halpern and Riccardo Pucella, *A Logic for Reasoning about Evidence*, *Journal of Artificial Intelligence Research* (**JAIR**), Vol. **26**, pp. 1–34 (May 2006; `doi:10.1613/jair.1838`; preprint `arXiv:cs/0405098v3`)
- **Primary Source Audited:** Compiled published **JAIR Vol. 26 (2006), pp. 1–34** Version of Record PDF (`34 pp.`, `341 KB`, downloaded from `https://jair.org/index.php/jair/article/download/10452/25054`; canonical DOI landing URL `https://jair.org/index.php/jair/article/view/10452`). Copyright printed on VoR p. 1: `© 2006 AI Access Foundation. All rights reserved.` (JAIR diamond open-access journal, freely readable VoR PDF with no paywall; preprint `arXiv:cs/0405098v3` under arXiv license). Confirmed via web search that JAIR 26 IS the final journal Version of Record (no paywalled extension exists).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All Pass-1 blocking issues resolved cleanly: (1) `PROOF.md` Part 1 math bug fixed — removed false `Lemma A.4` "iff" claim, encoded Theorem 5.3 directly over input $(\Phi_h, \Phi_o)$, and proved the self-contained **$+2$ Small-Model Lemma** for Theorem 5.4 [repairing the VoR p. 28 mass-sum bug]; (2) all section/theorem/equation/symbol references in `TARGET.md`, `PROOF.md`, and `verify.py` aligned to compiled JAIR 26 [Section 5 pp. 16–18, verbatim Footnote 6 pp. 17–18, Theorems 5.3–5.4 p. 18, Section 6 pp. 18–20, Theorem 2.4 p. 8, Eqs. (1)–(2) pp. 5–6, $\mathrm{w}(ob, h)$, $\|\varphi\|$], all `.tex`/`.src`/hashes/line-numbers/internal labels/Gate heading stripped [`0` prose hygiene hits, `0` dangling citations], `vor_url` + JAIR diamond-OA `license` added while preserving bare YAML `status: candidate` and `owner: scout-1`; (3) `verify.py` added pure-integer `verify_plus2_small_model()` and exits `0` under `-B -W error -u` with `VERIFY_STRICT_AST_VIOLS: []` [zero imports, zero floats, zero `/`, `//`, `**`, `%`] and `0` `__pycache__`; independent clean-room verification passes.)*

---

## 1. Primary-Source Statement, Definitions, and Compiled VoR Alignment

Verified against all 34 pages of the compiled published **JAIR Vol. 26 (2006), pp. 1–34** VoR PDF:

1. **Exact VoR Mapping (correcting raw `.tex` numbering/labels in `TARGET.md` and `PROOF.md`):**
   - **Section 2 (pp. 3–9):** Evidence space $\mathcal{E} = (\mathcal{H}, \mathcal{O}, \boldsymbol{\mu})$ with relevance ($\forall ob \in \mathcal{O},\, \exists h \in \mathcal{H}: \mu_h(ob) > 0$, p. 4); **Equation (1) (p. 5)** for $w_{\mathcal{E}}(ob, h) = \mu_h(ob) / \sum_{h' \in \mathcal{H}} \mu_{h'}(ob)$; **Equation (2) (p. 6)** for Dempster update $\mu_{ob} = \mu_0 \oplus w_{\mathcal{E}}(ob, \cdot)$; **Theorem 2.4 (p. 8, proof pp. 24–25)** for `WF1`/`WF2` characterization (note JAIR p. 25 line 1 prints a harmless typo `f(ob_i, h) / x_i^*` where p. 8 correctly has $\mu_h(ob_i) = \alpha_i f(ob_i, h)$).
   - **Section 3 (pp. 9–13):** Logic $\mathcal{L}^{fo\text{-}ev}(\Phi_h, \Phi_o)$, basic terms $\Pr^0(\rho)$, $\Pr(\rho)$, $\mathrm{w}(ob, h)$ (printed `w(ob, h)`, NOT `We(o, h)`), evidential worlds $w = (h, ob, \mu, \mathcal{E})$ (pp. 11–12).
   - **Section 4 (pp. 13–16):** Axiomatization $\mathbf{AX}(\Phi_h, \Phi_o)$, Axiom **E3** (p. 15), **Theorem 4.1 (p. 16, proof pp. 26–27)**.
   - **Section 5 (*Decision Procedures*, pp. 16–18 — NOT Section 4!):**
     - Input length $|\varphi|$ and max coefficient bit-length $\|\varphi\|$ (p. 16, NOT `norm(phi)`).
     - Quantifier-free polynomial fragment $\mathcal{L}^{ev}(\Phi_h, \Phi_o)$ (p. 17).
     - **Footnote 6 (pp. 17–18, verbatim from compiled JAIR VoR):**
       > "In a preliminary version of this paper (Halpern & Pucella, 2003), we examined the quantifier-free fragment of $\mathcal{L}^{fo\text{-}ev}(\Phi_h, \Phi_o)$ that uses only linear inequality formulas, of the form $a_1 t_1 + \dots + a_n t_n \ge c$, where each $t_i$ is a basic term. We claimed that the problem of deciding, given $\Phi_h$ and $\Phi_o$, whether a formula $\varphi$ of this fragment is satisfiable in an evidential world is NP-complete. We further claimed that this result followed from a small-model theorem: if $\varphi$ is satisfiable, then it is satisfiable in an evidential world over a small number of hypotheses and observations. While this small-model theorem is true, our argument that the satisfiability problem is in NP also implicitly assumed that the numbers associated with the probability measure and the evidence space in the evidential world were small. But this is not true in general. Even though the formula $\varphi$ involves only linear inequality formulas, every evidential world satisfies axiom **E3**. This constraint enables us to write formulas for which there exist no models where the probabilities and weights of evidence are rational. For example, consider the formula
       > $$\Pr^0(h_1) = \mathrm{w}(ob_1, h_1) \land \Pr^0(h_2) = 1 - \Pr^0(h_1) \land \Pr(h_1) = 1/2 \land \mathrm{w}(ob_1, h_2) = 1/4$$
       > Any evidential world satisfying the formula must satisfy
       > $$\Pr^0(h_1) = \mathrm{w}(ob_1, h_1) = -1/8(1 - \sqrt{17})$$
       > which is irrational. The exact complexity of this fragment remains open. We can use our techniques to show that it is in PSPACE, but we have no matching lower bound. (In particular, it may indeed be in NP.) We re-examine this fragment of the logic in Section 6, under a different interpretation of weights of evidence."
     - **Theorem 5.3 (p. 18, proof pp. 29–30):** PSPACE decision procedure for $\mathcal{L}^{ev}(\Phi_h, \Phi_o)$ given $\Phi_h, \Phi_o$.
     - **Theorem 5.4 (p. 18, proof p. 30):** PSPACE decision procedure for existential $(\Phi_h, \Phi_o)$ with $\varphi \in \mathcal{L}^{ev}(\Phi_h, \Phi_o)$.
   - **Section 6 (*Normalized Versus Unnormalized Likelihoods*, pp. 18–20 — NOT Section 5!):** Explicitly disclaimed as out of scope.
   - **Appendix A (pp. 24–33):** **Lemma A.4 (pp. 27–28)** (small-sets lemma).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Part 1 (Membership in $\exists\mathbb{R}$) — **Pass-1 Gap Fixed & Verified Sound in Pass 2**

Pass 1 caught a false "iff" citation to Lemma A.4 (`|\Phi_h'| = |\mathcal{H}| + 1, |\Phi_o'| = |\mathcal{O}| + 1`) for fixed $(\Phi_h, \Phi_o)$ (refuted by $\Phi_h = \{h_1\}, \varphi = \neg h_1$ and by $\Phi_h = \{h_1, h_2, h_3\}, \Phi_o = \{ob_1, ob_2\}, \varphi = (\mathrm{w}(ob_1, h_1) = 1/2 \land \mathrm{w}(ob_2, h_1) = 1/2)$) as well as the mass-sum bug in the VoR's Lemma A.4 proof on p. 28.

Pass 2 verified the patched Part 1 in `PROOF.md` line-by-line:
- **Theorem 5.3 (fixed input $(\Phi_h, \Phi_o)$):** Encoded **directly over $(\Phi_h, \Phi_o)$** with $n_h = |\Phi_h|, n_o = |\Phi_o|$ (no small-model collapse invoked), size polynomial in $|\Phi_h| + |\Phi_o| + |\varphi| + \|\varphi\|$, correcting the VoR p. 26 $v_{n_h} \to v_{n_o}$ typo and explicitly requiring $\sum_j x_j z_{i,j} > 0$ for Eq. (2)'s denominator. **100% SOUND.**
- **Theorem 5.4 (existential $(\Phi_h, \Phi_o)$):** Self-contained **$+2$ Small-Model Lemma** ($|\Phi_h'| = |\mathcal{H}| + 2$, $|\Phi_o'| = |\mathcal{O}| + 2$, $K = |\Phi_h \setminus \mathcal{H}| + 2$, $\mathcal{O}_{\mathrm{sink}}$, handling $m_{\mathrm{extra}} = 0$, $A = 0$, and $A > 0$ with $ob_{\mathrm{true}} \notin \mathcal{O}$) checked across all subcases: valid probability measures, strict relevance on every $ob \in \Phi_o'$, exact preservation of $w_{\mathcal{E}}(ob, h_j)$ on $\mathcal{O} \times \mathcal{H}$, and exact preservation of $\Pr^0(\rho)$ and $\Pr(\rho)$ (including complement mass on $\Phi_h \setminus \mathcal{H}$) for every $\rho \in \mathcal{L}_h(\mathcal{H})$. **100% SOUND.**

### 2.2 Part 2 ($\exists\mathbb{R}$-Hardness of $\mathcal{L}^{ev}_{\mathrm{lin}}(\Phi_h, \Phi_o)$) — **100% SOUND**

Verified every single step and algebraic identity:
- **Step 2.1 ($\mathrm{ETR} \to (\mathcal{L}, \mathcal{M})$ over $\mathbb{R}^n$):** Pushing negations, Tseitin-style real-zero encoding ($p - u^2$, $p u^2 - 1$, $w_G^2 + w_H^2$, $w_G w_H$), and binary constant flattening ($2 y_r - y_{r+1} \in \{0, -1\}$) all have coefficients in $\{-1, 0, 1, 2\}$ and are sound by structural induction (with distinct fresh auxiliary variables per subformula occurrence).
- **Step 2.2 (Projective homogenization into $[-1, 1]$):** $v_0 = 1 / (1 + \sum |y_i|) \in (0, 1]$, $v_i = v_0 y_i = p_i - q_i \in [-1, 1]$, $p_i, q_i \ge 0$, $v_0 + \sum (p_i + q_i) = 1$, $v_{a_j} v_{b_j} = v_0 v_{c_j}$ (including $a_j, b_j, c_j = 0$). Exact equivalence.
- **Steps 2.3–2.4 (Anchor-normalized Dempster gadget, $M = 3n + 2m + 1$, $\alpha = \frac{1}{16M}$, $\beta = \frac{1}{32M}$, $S = \frac{9}{32}$):**
  - Soundness ($\Leftarrow$): Constraints (1) force zero mass outside $H$ (so the reduction simultaneously yields $\exists\mathbb{R}$-hardness for **both** fixed $(\Phi_h, \Phi_o)$ and existential $(\Phi_h, \Phi_o)$!). Anchor (2) forces $S = \frac{1/4}{8/9} = \frac{9}{32} > 0$, giving $9M p_h = 32 M a_h w_h$. In (6), $32M \alpha = 2$ cancels the linear cross-terms identically, leaving $32 M \beta^2 (v_a v_b - v_0 v_c) = 0$.
  - Completeness ($\Rightarrow$): Every numerical bound checked exactly ($a_{h_{da}} \in [1/32, 3/32]$, $T \in [27/4096, 71/4096]$, $w_1(h_s) \in [57/1408, 101/1408] \subset (1/32, 1/8)$, $w_1(h_{dw}) > 17/64$, every $w_1(h) \in (0, 1/2]$, $\mu_h(o_1) = w_1(h) > 0$, $\mu_h(o_2) = 1 - w_1(h) \ge 1/2 > 0$, $\sum a_h = \sum w_1(h) = 1$, $\sum a_h w_1(h) = 9/32$, all priors/likelihoods/weights/posteriors strictly positive).

---

## 3. Verifier Execution, AST Audit, and Independent Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`) — Verbatim Pass-2 Output & AST Check

Command:
```bash
.venv/bin/python -B -W error -u targets/halpern-cs0405098-evidence-etr/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
OK analytic bounds: all margins strictly positive, S = 9/32, WF1/WF2 exact
OK Boolean/binary-const flattening checks
OK paper irrational example (4x^2 + x - 1 = 0, disc = 17)
OK +2 Small-Model Lemma (m_extra=0, A=0, A>0 w/ ob_true outside O)
OK forward empty_0x0 |H|=5 M=1 |cons|=11
OK forward linear_only |H|=11 M=7 |cons|=25
OK forward rational_fracs_with_zero |H|=21 M=17 |cons|=48
OK forward square_and_cross |H|=21 M=17 |cons|=47
OK forward large_values_stress |H|=16 M=12 |cons|=36
OK forward const_mul_y0 |H|=15 M=11 |cons|=34
OK forward unit_circle_pyth |H|=21 M=17 |cons|=46
OK reject bad_mul failed_cons=1
OK reject bad_lin failed_cons=1
OK reject bad_circle failed_cons=1
PASS (7 forward + 3 reject cases + +2 small-model check verified)
```

Strict external AST audit of patched `verify.py`: **`VERIFY_STRICT_AST_VIOLS: []`** (`0` imports, `0` floats/complex, `0` `/`, `//`, `%`, `**`, `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`), `0` raw `.tex` refs, and `0` `__pycache__`.

### 3.2 Independent Clean-Room Verification (`/tmp/independent_halpern_audit.py`)

Re-ran independent zero-shared-code, zero-float, zero-division script:

Command:
```bash
.venv/bin/python -B -W error -u /tmp/independent_halpern_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
INDEP_PLUS2_SMALL_MODEL_OK: exact preservation of priors, weights, posteriors, and complement mass!
INDEP_IRRATIONAL_SQRT2_GADGET_OK: exact Q(sqrt(2)) world satisfies S=9/32 & mul linear constraint!
INDEPENDENT_HALPERN_AUDIT_DONE
```

---

## 4. Pass-2 Disposition (`PASS`)

All Pass-1 blocking issues are resolved:
1. **`PROOF.md`:** Part 1 math bug fixed cleanly (direct existential RCF encoding over $(\Phi_h, \Phi_o)$ for Theorem 5.3; self-contained $+2$ Small-Model Lemma for Theorem 5.4); Part 2 ($\exists\mathbb{R}$-hardness) 100% sound; all citations & symbols aligned to compiled JAIR Vol. 26 (2006) VoR; `HYGIENE[PROOF.md]: 0 hits`, `0` dangling citations.
2. **`TARGET.md`:** Aligned to compiled JAIR 26 VoR (Section 5 pp. 16–18, verbatim rendered Footnote 6 pp. 17–18, Theorems 5.3–5.4 p. 18, Section 6 pp. 18–20, Theorem 2.4 p. 8, Eqs. (1)–(2) pp. 5–6, $\mathrm{w}(ob, h)$, $\|\varphi\|$); all `.tex`/`.src`/hashes/line-numbers/internal labels/Gate heading stripped (`HYGIENE[TARGET.md]` contains only L6 `owner: scout-1`, `0` prose leaks, `0` dangling citations); `vor_url: "https://jair.org/index.php/jair/article/view/10452"` and JAIR diamond-OA `license` added; bare YAML `status: candidate` and `owner: scout-1` preserved verbatim.
3. **`verify.py`:** Raw TeX comment refs replaced with JAIR VoR refs, pure-integer `verify_plus2_small_model()` added, exits `0` under `.venv/bin/python -B -W error -u` with `VERIFY_STRICT_AST_VIOLS: []` and `0` `__pycache__`.

**Final Verdict: `PASS`** — ready for independent Gate 3 novelty audit.
