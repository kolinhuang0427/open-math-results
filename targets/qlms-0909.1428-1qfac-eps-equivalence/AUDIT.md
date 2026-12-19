# Blind Adversarial Audit: `qlms-0909.1428-1qfac-eps-equivalence`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/0909.1428/main.tex` (`arXiv:0909.1428v5`, ll. 486–540 Def. 1, l. 1527 §6), external theorem primary source `tools/.arxiv_cache/eprint/2106.01853.src` (`intro.tex` `the:main`), `TARGET.md`, `PROOF.md`, `verify.py` (AST zero-float check + run → exit `0`, `PASS`), `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 4 tiny non-blocking precision notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 13) matches `tools/.arxiv_cache/eprint/0909.1428/main.tex` Section 6 (l. 1527) word-for-word:
  > *"What would be the consequences of relaxing the notion of equivalence between automata to equivalence up to $\varepsilon$? More precisely, for instance, one should investigate the equivalence problem when two automata are considered equivalent iff their acceptance probability distributions over the strings do not differ more than $\varepsilon$ at each string."*
- **Model match (`main.tex` Def. 1, ll. 486–538):** 9-tuple `1QFAC` $(S, Q, \Sigma, \Gamma, s_0, |\psi_0\rangle, \delta, \mathbb{U}, \mathcal{M})$, projective measurements $\mathcal{M}_s = \{P_{s, \gamma}\}$, and output probability $\|P_{s, \gamma} |\psi\rangle\|^2$ match `PROOF.md` ll. 7–9 verbatim.
- **Full settlement (`CHARTER.md` L15):** Decides both non-strict $\varepsilon$-equivalence ($\forall w, \gamma,\, |p_1(w,\gamma) - p_2(w,\gamma)| \le \varepsilon$, matching *"do not differ more than $\varepsilon$"*) and uniform strict $\varepsilon$-equivalence ($\sup_w \max_\gamma |p_1 - p_2| < \varepsilon$) in elementary time for arbitrary algebraic-entry `1QFAC`s (in a number field $K \subset \overline{\mathbb{Q}}$) and algebraic $\varepsilon \in [0, 1]$, and proves the structural consequences distinguishing $\varepsilon > 0$ from $\varepsilon = 0$ (non-transitivity breaking quotient minimization, and absence of any dimension-only finite-word cutoff). Transparently disclaims non-uniform pointwise strict `< \varepsilon` (exact boundary hitting / higher-dimensional orbit problem).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Step 1 — Lemma 1 (Exact Closure Inside an SCC, ll. 30–57): SOUND.**
  - Product DFA $(S_{\mathrm{reach}}, \Sigma, s_0, \delta)$ with bi-invariant Frobenius metric on compact $G = U(n_1) \times U(n_2)$ and continuous $f_{s,\gamma}$: non-strict $\le \varepsilon$ and uniform strict $< \varepsilon$ reduce exactly to $\max_{K_s} |f_{s,\gamma}| \le \varepsilon$ and $< \varepsilon$ respectively (equivalent to $f_{s,\gamma}^2 \le \varepsilon^2$ and $< \varepsilon^2$ for all $\varepsilon \in [0, 1]$, including $\varepsilon = 0$).
  - Submonoid $\implies$ subgroup proof via convergent subsequence $x^{r_j} \to y$ and bi-invariance $d(x^{-1}, x^{r_{j'}-r_j-1}) = d(x^{r_j}, x^{r_{j'}}) < \delta$ is exact.
  - Verified left-multiplied edge factorization $W(e) = B_v^{-1} g_e A_u^{-1} = A_v (\gamma_v^{-1} g_e) A_u^{-1}$, path telescoping $W(w; u) \in A_v \Gamma_C A_u^{-1}$ (including $m = 0$), and reverse inclusion $A_v K_{s^*, s^*}^{(C)} B_u = A_v \overline{\Gamma_C} A_u^{-1} \subseteq K_{u, v}^{(C)}$ via $B_u = \gamma_u A_u^{-1}$ and $\gamma_u \in \Gamma_C$.
- **Step 1 — Lemma 2 (Condensation DAG Closure Formula, ll. 59–62): SOUND.** Finite union over SCC-skeletons $\tau \in \mathcal{T}_s$ + continuity/compactness of product multiplication in Hausdorff $G$ yields exact equality $K_s = \bigcup_{\tau \in \mathcal{T}_s} \overline{M_\tau}$ with $\overline{M_\tau} = K_{u_r, v_r}^{(C_r)} W(e_{r-1}) \cdots K_{u_1, v_1}^{(C_1)}$.
- **Step 2 (Realification, Restriction of Scalars, Zariski Closure, Real-Algebraicity, ll. 64–81): SOUND.**
  - Realification $\Phi(W_1, W_2) = \mathrm{diag}(\iota(W_1), \iota(W_2)) \in O(2d)$ preserves inner products and turns $f_{s,\gamma}$ into a real degree-$2$ polynomial in the matrix entries.
  - Restriction of scalars $\rho : \mathrm{GL}_{2d}(L) \hookrightarrow \mathrm{GL}_{2dD}(\mathbb{Q})$ conjugates via $P = V \otimes I_{2d}$ to $\mathrm{diag}(\sigma_1(M), \dots, \sigma_D(M))$.
  - Verified `arXiv:2106.01853v6` Theorem 1.1 (`intro.tex` `the:main`): computes a finite generating set $\{q_{C,\ell}\} \subset \mathbb{Q}[Z]$ of the vanishing ideal of $H_C^{\mathrm{res}} = \overline{\rho(\Phi(\Gamma_C))}^{\mathrm{Zar}}$ in elementary time. Note that since every $M \in \Phi(\Gamma_C)$ has $\det(M) = 1$ (from $\det(\iota(W)) = |\det W|^2 = 1$) and $M^T M = I_{2d}$, the equations $\det(Z) - 1 = 0$ and $(P Z P^{-1})^T (P Z P^{-1}) = I_{2dD}$ lie in $I(\rho(\Phi(\Gamma_C)))$, so every zero in $\mathbb{C}^{2dD \times 2dD}$ automatically belongs to $\mathrm{SL}_{2dD}(\mathbb{C}) \subset \mathrm{GL}_{2dD}(\mathbb{C})$.
  - Block-diagonality in the $P$-basis is Zariski-closed, so top-left projection $\pi : H_C^{\mathrm{res}} \to \mathrm{GL}_{2d}(\mathbb{C})$ is a morphism of linear algebraic groups; its image is Zariski-closed (Humphreys §7.4 Prop. B), giving $\overline{\Phi(\Gamma_C)}^{\mathrm{Zar}} = \pi(H_C^{\mathrm{res}})$.
  - Real-algebraicity of compact linear groups (Onishchik–Vinberg Ch. 5 §2 Thm. 5) plus $I_{\mathbb{C}}(K) = I_{\mathbb{R}}(K) \otimes_{\mathbb{R}} \mathbb{C}$ yields exact equality $\overline{\Phi(\Gamma_C)} = \overline{\Phi(\Gamma_C)}^{\mathrm{Zar}} \cap \mathrm{GL}_{2d}(\mathbb{R})$.
- **Step 3 ($\mathrm{Th}(\mathbb{R})$ Decision Procedure, ll. 82–90): SOUND.** Closed formula over $\mathrm{Th}(\mathbb{R}, +, \cdot, 0, 1, <)$ with elementary bit-size ($|\mathcal{T}_s| \le |S_{\mathrm{reach}}|^{|S_{\mathrm{reach}}|} |\Sigma|^{|S_{\mathrm{reach}}|}$ for nonempty $\Sigma$) and bounded quantifier alternation ($\exists \forall$ in prenex form) is decided in elementary time via Renegar (1992) / BPR06 Thm. 14.11.
- **Theorem 2 (Structural Consequences, ll. 94–107): SOUND.** Non-transitivity for all $\varepsilon \in (0, 1)$ ($p_1 = 0, p_2 = \varepsilon, p_3 = \min(1, 2\varepsilon)$, plus distinct-language $\varepsilon = 1/2$ witness) and no dimension-only cutoff ($R_t \in SO(2, \mathbb{Q})$, $|\sin(m\theta_t)| \le m|\sin\theta_t|$, Niven's theorem + Kronecker density) are completely elementary and exact.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Notes & Scope Caveats

1. **Basis ordering for $\rho$ (`PROOF.md` l. 68):** Explicitly note the $\mathbb{Q}^D \otimes \mathbb{Q}^{2d}$ basis ordering ($D \times D$ grid of $2d \times 2d$ blocks) so $P = V \otimes I_{2d}$ diagonalizes $\rho(M)$ literally.
2. **Affine vanishing ideal (`PROOF.md` l. 76):** Note $\det(\iota(W)) = |\det W|^2 = 1$ implies $\det(Z) - 1 \in I(\rho(\Phi(\Gamma_C)))$, so every affine zero in $\mathbb{C}^{2dD \times 2dD}$ lies in $\mathrm{GL}_{2dD}(\mathbb{C})$ automatically.
3. **Prenex quantifier blocks (`PROOF.md` ll. 87–90):** Moving $\exists Z$ out of the antecedent of $\implies$ yields a 2-block ($\exists \forall$) prenex formula (stronger than *"at most 3"*).
4. **Endpoint for $t = 3$ (`PROOF.md` l. 106):** At $t = 3$, $\cos\theta_3 = 4/5 \in [4/5, 1)$ (closed left endpoint); the explicit choice $t = \lceil 2M/\sqrt{\varepsilon} \rceil + 3 \ge 6$ on l. 98 lies strictly in $(4/5, 1)$.
5. **Scope caveats (*What is not established*):** Pointwise strict $\varepsilon$-equivalence ($\forall w, |p_1(w,\gamma) - p_2(w,\gamma)| < \varepsilon$ without uniformity) is not decided (connects to exact boundary hitting / higher-dimensional orbit problem noted open in `arXiv:2608.29319v1`). Complexity is elementary time (tower of exponentials via `arXiv:2106.01853v6`), not $\mathsf{P}$ or $\mathsf{PSPACE}$. Written proof, internally audited and symbolically verified on core algebraic identities; not peer-reviewed and not Lean-formalized.
