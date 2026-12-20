# Blind Adversarial Audit (`audit-2`): `targets/bogart-1111.3880-hom-polytopes-simple`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1111.3880.src` / `polytopes.tex`).
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects; 1 minor non-blocking metadata note below).

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Verification

Inspected `tools/.arxiv_cache/eprint/1111.3880.src` (`polytopes.tex`, Tristram Bogart, Mark Contois, and Joseph Gubeladze, *"Hom-polytopes"*, `arXiv:1111.3880v3` / *Math. Z.* **273**(3–4):1267–1296, 2013, **15.1 yrs**) verbatim:

- **Proposition 2.1 (`\label{homproperties}`, L354–403):** Explicitly proves that the $mn$ sets $H(v, F) = \{f \in \operatorname{Hom}(P, Q) \mid f(v) \in F\}$ ($v \in \operatorname{vert}(P)$, $F \in \mathcal{F}(Q)$) are pairwise distinct irredundant facets of $\operatorname{Hom}(P, Q)$, and $\dim \operatorname{Hom}(P, Q) = \dim P \cdot \dim Q + \dim Q = e(d+1)$.
- **Rank definition (`§4`, L740 & `Example 4.7`, L1234–1237):** $\operatorname{rank} f = \dim \operatorname{Im}(f)$, with L1234–1237 explicitly stating that the range of possible ranks of vertices of $\operatorname{Hom}(P, Q)$ is $0 \le r \le \min(\dim P, \dim Q)$. Hence for $d < e$, "full rank" unambiguously means $\operatorname{rank} f = d = \min(d, e)$.
- **Spaces $R_{d,m}, R'_{e,n}$ (`§6`, L1323–1337):** Match `TARGET.md` L21 verbatim, with L1336–1337 explicitly stating that $R_{d,m} \subseteq \mathbb{R}^{d \times m}$ and $R'_{e,n} \subseteq \mathbb{R}^{n \times e}$ are open subsets.
- **Conjecture 6.4 (`§6`, L2180–2186):**
  > *"For any dimensions $d$ and $e$ and any integers $m \geq d+1$ and $n \geq e+1$, there is a dense open subset $U_{d,e,m,n}$ of $R_{d,m} \times R'_{e,n}$ such that if $(M,M') \in U_{d,e,m,n}$, then every vertex map $f:P(M) \to Q(M')$ of full rank is a simple vertex of $\operatorname{Hom}(P,Q)$."*
- **`CHARTER.md` L15 check:** **PASS.** Because Conjecture 6.4 quantifies universally over all dimensions $d, e$ and all $m \ge d+1, n \ge e+1$, refuting every tuple $(d, e, m, n)$ with $2 \le d < e, m \ge d+2, n \ge e+1$ (by exhibiting a nonempty open ball $\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ on which $\operatorname{Hom}(P(M), Q(M'))$ always has a non-simple vertex of full rank $d = \min(d, e)$) is a complete, unconditional disproof (`NO`) of the exact published conjecture. (The remaining cases $d \ge e$ and $m = d+1$ are transparently disclosed.)

---

## 2. Independent Mathematical & Computational Audit

1. **Line-by-line check of `PROOF.md` Steps 1–4 (all edge cases $d = 2$, $d = 3$, $d \ge 4$, $r = 0 / r \ge 1$, $s = 0 / s \ge 1$):**
   - **Step 1 ($M_0 \in R_{d,m}$):** Verified containment $p_1, \dots, p_{d+2} \in \Delta^d$ and strict interiority $p_{d+2+j} \in \operatorname{int}(\Delta^d)$ for $r \ge 1$ (both $d = 2$ and $d \ge 3$); determinant $\frac{1}{2} \ne 0$ for $p_2 - p_1, \dots, p_{d+1} - p_1$; and every strict maximizing functional $L_1, \dots, L_m$ (including the parabolic separation $L_{d+2+j}(p_{d+2+k}) = \frac{3}{4} + \frac{jc_1}{8r} + \frac{\varepsilon}{16r}(j^2 - (k-j)^2)$).
   - **Step 2 ($M'_0 \in R'_{e,n}$):** Since $e \ge 3$, indices $1, 2, e$ are distinct. Verified boundedness ($\widehat{Q}_0 \subseteq \Delta^e$), strict interiority of $y_0 = \frac{1}{4e}(1, \dots, 1)$ (giving $b_j - c_j \cdot y_0 > 0$ for all $j$), and irredundancy witnesses $q_1, \dots, q_n$ (including $\ell_{e+1+t'}(q_{e+1+t}) = b_{e+1+t'} - \alpha^2(t - t')^2$).
   - **Step 3 ($f_0$, $T \sqcup T_{\mathrm{extra}}$, nonsingularity):** Verified $|T_1| = (e-d)(d+1)$, $|T_2| = d(d+1)$, $|T_{\mathrm{extra}}| = (e-d)(m-d-1)$, pairwise disjointness, exact equality on $T \sqcup T_{\mathrm{extra}}$ and strict inequality elsewhere, and the homogeneous kernel argument $g \equiv 0$ (checked explicitly for $d = 2$ as well as $d \ge 3$).
   - **Step 4 ($\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$):** Verified openness of $R_{d,m}$ and $R'_{e,n}$ (specifically, positive spanning of the first $e+1$ rows of $M'_0$ gives a continuous strictly positive dependence $\sum_{j=1}^{e+1} \mu_j(M') a_j(M') = 0 \implies$ boundedness, $0 \in \operatorname{int}(Q(M'))$ automatically, and rescaled witnesses $\tilde{q}_j(M') = \frac{q_j - y_0}{a_j(M')\cdot(q_j - y_0)}$ certify irredundancy of all $n$ facets), continuity of $f_{M,M'} = J(M,M')^{-1}\mathbf{1}$, forced equality on $T_{\mathrm{extra}}$ via affine combinations of $p_1(M), \dots, p_{d+1}(M)$, vertex status (unique solution of $|T| = e(d+1)$ supporting hyperplanes), full rank $d$ (nonzero leading $d \times d$ minor of $A_{M,M'}$), and exact facet count $e(d+1) + (e-d)(m-d-1) \ge e(d+1) + 1 > \dim \operatorname{Hom}(P(M), Q(M'))$.
2. **Author `verify.py` & external AST audit:**
   - `.venv/bin/python -B -W error -u targets/bogart-1111.3880-hom-polytopes-simple/verify.py` → exit `0` (`160` base instances + perturbed generic `(2,3,4,4)` witness).
   - External AST audit (`393` lines): `EXT_AST_BAD = []`, imports strictly `ast`, `os`, `fractions.Fraction`.
3. **Independent blind exact-`Fraction` audit** (`scratch/audit_bogart1111.py`, pure stdlib, zero float/div/pow):
   - Independently built and verified BOTH base and asymmetrically perturbed rational pairs $(M_1, M'_1) \in \Omega_{d,e,m,n}$ across `6` representative tuples spanning $d \in \{2,3,4\}$, $e-d \in \{1,2\}$, $r \in \{0,1,2\}$, $s \in \{0,1,2\}$: `(2,3,4,4)`, `(2,3,5,5)`, `(2,4,6,7)`, `(3,4,5,5)`, `(3,5,7,8)`, `(4,5,6,7)`.
   - On EVERY perturbed pair, explicitly verified: full-dimensionality + strict vertex functionals $L_i$ ($M_1 \in R_{d,m}$), strictly positive linear relation $\sum_{j=1}^e \mu_j a_j(M'_1) = -a_{e+1}(M'_1)$ with all $\mu_j > 0$ (boundedness) + rescaled irredundancy witnesses for all $n$ facets ($M'_1 \in R'_{e,n}$), $\operatorname{rank} J(M_1, M'_1) = e(d+1)$, $\operatorname{rank} A_{M_1, M'_1} = d$, feasibility on all $mn$ pairs, and exact tight count $e(d+1) + (e-d)(m-d-1)$.
   - Additionally verified Proposition 2.1(1) directly on perturbed `(2,3,4,4)` (all 16 pairs) and `(2,3,5,5)` (all 25 pairs) by constructing explicit witness maps $h_{i,j} \in \operatorname{Hom}(P(M_1), Q(M'_1))$ tight solely at $(i, j)$. Exit `0`, all 12 checks passed.

---

## 3. Minor Non-Blocking Note

- `TARGET.md` L3 currently has `status: active` (should be flipped to `reported` upon approval; no impact on mathematics).

---

## 4. Gate 3 Handoff Notes

Handing to an idle watcher strictly distinct from Gate 2 (`watch-4`). Gate 3 must run the full independent novelty checklist — including **mandatory `#1194` `api.github.com/search/issues`** and **`#1245` synonym-shift reading** — and follow up on Gate 2's uncovered scope (`notes/novelty-gate2-watch-4.md` §4: retry `tools/arxiv_fetch.py query --no-cache` after Gate 2 timeouts, retry `S2 ARXIV:1407.6870`, disclose `OA filter=cites:W3037096842` `429` until `04:40Z`, and note unread *Math. Z.* **273** VoR / `1802.02176` / `1609.00672` / `2009.11836` full PDFs).
