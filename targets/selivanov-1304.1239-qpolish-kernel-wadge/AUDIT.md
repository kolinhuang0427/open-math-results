# Blind Adversarial Audit: `selivanov-1304.1239-qpolish-kernel-wadge`

- **Auditor:** `audit-4` (strictly blind; `notes/` not listed or accessed)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Source Checked:** `tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex` (Victor Selivanov, *"Total Representations"*, `arXiv:1304.1239v1`, *LMCS* `9(2:05)2013`, pp. 1–30, `doi:10.2168/LMCS-9(2:05)2013`)
- **Verdict:** **`PASS`** (0 blocking or mathematical defects; 3 minor non-blocking localized proof errata listed in §4 for optional cleanup before publication)

---

## 1. Verbatim Statement & Primary-Source Alignment

- **Verbatim problem statement (`TARGET.md:9` vs. `1304.1239v1.tex:1634–1650`):** Exact word-for-word match.
- **Definitions & results cited from `1304.1239v1.tex`:**
  - Borel hierarchy Definition `\ref{d-bh}` (`L410–420`, with $\mathbf{\Sigma}^0_2 = ((\mathbf{\Sigma}^0_1)_d)_\sigma$ at `L452`).
  - Hausdorff difference hierarchy $D_\alpha$ and ordinal parity $r(\alpha)$ (`L465–486`).
  - Proposition `\ref{pi2}` (`L605–608`: quasi-Polish $\iff$ homeomorphic to a $\mathbf{\Pi}^0_2$-subspace of $P\omega$).
  - Proposition `\ref{adm}` (`L1554–1560`: countably based $X$ is quasi-Polish $\iff$ has open continuous TR $\iff$ has admissible TR).
  - Proposition `\ref{inv}` (`L1616–1623`: $E_\alpha \in \mathbf{\Pi}^0_2(\mathcal{N})$ and $E_\alpha \equiv_W E_\beta$ for admissible TRs of homeomorphic quasi-Polish spaces).

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Preliminaries (`PROOF.md:1–28`):** Monotonicity of $\{L_\xi(S)\}$ and alternating inclusion $L_{\xi+1}(W\setminus S) \subseteq L_\xi(S)$ (hence $L_\lambda(S) = L_\lambda(W\setminus S)$ for limit $\lambda > 0$) verified by transfinite induction for both parities and limit steps.
- **Lemma 1 (`PROOF.md:34–64`):** **Airtight.** Transfinite Hausdorff residue characterization $S \in \mathbf{\Sigma}^{-1}_\xi(W) \iff H_\xi(S) = \emptyset$, $S \in \mathbf{\Pi}^{-1}_\xi(W) \iff H_\xi(W\setminus S) = \emptyset$, and $S \in \mathbf{\Delta}^{-1}_\lambda(W) \iff L_\lambda(S) = \emptyset$ (for infinite limit $\lambda$) verified in both directions for both even and odd $\xi$.
- **Lemma 2 (`PROOF.md:66–77`):** **Airtight.** Open continuous surjection $f : Y \to Z$ commutes with topological closure ($f^{-1}(\overline{T}) = \overline{f^{-1}(T)}$), hence with $L_\xi$ and $H_\xi$, and preserves emptiness by surjectivity.
- **Lemma 3 (`PROOF.md:79–106`):** **Airtight.** Second countability of $X \times X$ yields stabilization at an even $\xi_0 < \omega_1$ with closed quasi-Polish kernel $L^* = L_{\xi_0}(\Delta_X)$. Self-contained Baire proof via Proposition `\ref{adm}` (`L106`) is exact. When $L^* \neq \emptyset$, density of both $L^* \cap \Delta_X$ and $L^* \setminus \Delta_X$ in $L^*$ makes every locally closed subset of $L^* \cap \Delta_X$ or $L^* \setminus \Delta_X$ nowhere dense in $L^*$, showing $\Delta_X \in \mathbf{\Sigma}^0_2(X \times X)$ would make $L^*$ meager in itself, contradiction.
- **Theorem 1 (`PROOF.md:108–135`):** **Airtight.** Pulling back $\Delta_X$ along the open continuous surjection $f(\langle a, b \rangle) = (\beta(a), \beta(b))$ (from Proposition `\ref{adm}`) and applying Proposition `\ref{inv}`, Lemmas 1–3, and the Wadge hierarchy structure of $\mathbf{\Pi}^0_2(\mathcal{N})$ yields exact criteria for every level $\mathbf{\Sigma}^{-1}_\xi, \mathbf{\Pi}^{-1}_\xi, \mathbf{\Delta}^{-1}_{1+\xi}$ and $\mathbf{\Pi}^0_2$-completeness (including the simplified infinite-limit criterion $L_\lambda(\Delta_X) = \emptyset \wedge \forall \eta < \lambda,\, L_\eta(\Delta_X) \neq \emptyset$, verified via $\eta + 2 < \lambda$ and alternating inclusion).
- **Theorem 2 (`PROOF.md:139–175`):** **Airtight.** Verified all 6 low-level equivalences ($\mathbf{\Pi}^{-1}_0$, $\mathbf{\Sigma}^{-1}_1/\mathbf{\Delta}^{-1}_1$, $\mathbf{\Pi}^{-1}_1$ [Hausdorff quasi-Polish = Polish], $\mathbf{\Sigma}^{-1}_2$ [$N_2(X)$ closed, implying $T_1$], $\mathbf{\Pi}^{-1}_2$ [$X'$ closed and Hausdorff, via $\overline{\Delta_X^c} \cap \Delta_X = \Delta_{X'}$], $\mathbf{\Delta}^{-1}_2$).
- **Theorem 3A (`PROOF.md:179–191`):** **Airtight.** New limit-ordinal collapse theorem: for any first-countable space $X$ and infinite limit $\lambda < \omega_1$, assuming $L_{\lambda+1}(\Delta_X) = \emptyset$ and $(x, y) \in L_\lambda(\Delta_X)$, taking a decreasing neighborhood basis $\{W_k\}$ at $x$ and even $\xi_k \uparrow \lambda$ produces $(z_k, z_k) \in (W_k \times X) \cap L_{\xi_k}(\Delta_X)$, which converges to $(x, x)$ and forces $(x, x) \in \bigcap_{\xi < \lambda} L_\xi(\Delta_X) = L_\lambda(\Delta_X)$, contradicting $L_\lambda(\Delta_X) \cap \Delta_X = \emptyset$.
- **Theorem 3B (`PROOF.md:193–314`):** **All constructions, $\mathbf{\Pi}^0_2$ embeddings, functors, witness degrees, and the summary table are mathematically sound.**
  - Checked all 8 building blocks and their explicit $\mathbf{\Pi}^0_2$ embeddings into $P(I)$ ($I$ countable), verifying both induced topologies and exact $\mathbf{\Pi}^0_2$ cut-outs (with minor typos noted at `L204` and `L224` below).
  - Checked all 4 functors:
    - Functor 1 ($Z \times 2^\omega$): parity shifts match $L_m(\Delta) = L_m(\Delta_Z) \times \Delta_{2^\omega}$ and $L_{m+1}(\Delta^c) = L_m(\Delta_Z) \times \Delta_{2^\omega}$ for all $m \ge 1$.
    - Functor 2 ($Z^\top$): $L_{m+2}(\Delta) = L_m(\Delta_Z)$ and $L_{m+1}(\Delta^c) = L_m(\Delta_Z)$ for all $m \ge 1$.
    - Functor 3 ($Y_\lambda$, $\lambda \ge \omega$ limit): verified transfinite induction using $2 \cdot \nu = \nu$ for every infinite limit ordinal $\nu$ (so $2\alpha + 1, 2\alpha + 2 \uparrow \mu$ for all limit $\mu \le \lambda$), reaching $S_\lambda = Y^2$ and shifting $H_{\lambda+m}(\Delta_{Y_\lambda}) = H_m(\Delta_Y)$ for all $m \ge 0$.
    - Functor 4 (disjoint union): verified for both finite and countable disjoint unions (used for $\bigsqcup_n P_{\alpha_n}$ at $\mathbf{\Delta}^{-1}_\lambda$).
  - Checked all 5 witness families: $P_\alpha$ (with localized slip on `L258` noted below), $S_2 \times P_k$ (all 4 closed-form residue formulas verified), all finite levels via Functors 1, 2, 4, all infinite limit levels ($\bigsqcup_n P_{\alpha_n}$, $P_\lambda$, $2_\lambda$, $S_2[P_\lambda]$ — verified closedness of $Z$ and $\{(a,b),(b,a)\}$ and exact $\lambda+1, \lambda+2$ steps — plus Functor 3 shifts), and $(\omega+1, \text{Scott})$ (both $L^* = X^2$ and direct reduction from $\mathrm{INF}$).
  - Checked Summary Table (`PROOF.md:298–314`): accounts for every single Wadge degree of $\mathbf{\Pi}^0_2(\mathcal{N})$ with zero omissions.

---

## 3. Verifier & Independent Checks

- Ran `.venv/bin/python -B -W error -u targets/selivanov-1304.1239-qpolish-kernel-wadge/verify.py`: **exit code 0**, pure stdlib (`itertools`), AST-pure (`{'floats': [], 'divs': [], 'float_calls': []}`).
- Independently verified exact residues $L_m(\Delta_{P_k})$ and $L_m(\Delta_{P_k}^c)$ for $k = 1, 2, 3$ (confirming the localized `L258` observation below while confirming `L259–261` and all degrees hold identically).

---

## 4. Minor Non-Blocking Errata in `PROOF.md` (Recommended Polish Before Publication; `TARGET.md` Unaffected)

1. **`PROOF.md:204` (Building Block 6, $Y_\lambda$):** Writes *"opens are $\emptyset$, $\{\beta < \lambda : \beta \le \delta\}$ ($\delta < \lambda$), and $U \cup \lambda$ ($U \subseteq Y$ open)"*. For any limit ordinal $\lambda > \omega$, intermediate limit segments $\{\beta < \lambda : \beta < \mu\}$ are unions of these sets (and are used as open in Functor 3 at `L240`). Change *"opens"* to **"basic opens"** (or write $\{\beta < \lambda : \beta < \gamma\}$ for $\gamma \le \lambda$, matching Building Block 1). The embedding and $\mathbf{\Pi}^0_2$ cut-out match the generated topology identically.
2. **`PROOF.md:224` (Building Block 8, $(\omega + 1, \text{Scott})$):** Parenthetical *"(even $\mathbf{\Pi}^0_1$ in $P(\omega)$, hence quasi-Polish)"* is inaccurate: each factor $\{n+1 \notin S\} \cup \{n \in S\}$ is closed $\cup$ open, and the image $A = \{\emptyset, \{0\}, \{0,1\}, \dots, \omega\}$ is not Scott-closed in $P(\omega)$ (since $\omega \in A$ gives $\overline{A} = P(\omega)$, e.g. $\{0, 2\} \in \overline{A} \setminus A$). The displayed cut-out is $\mathbf{\Pi}^0_2$ in $P(\omega)$, which already suffices for quasi-Polishness. Replace *"even $\mathbf{\Pi}^0_1$"* with *"$\mathbf{\Pi}^0_2$"*.
3. **`PROOF.md:258` (Witness 1, $P_\alpha$):** Writes *"$L_{\lambda+2k}(\Delta_{P_\alpha}) = L_{\lambda+2k}(\Delta_{P_\alpha}^c) = \{(\alpha, \alpha)\}$ (if $\alpha > 0$)"*. For $k = 0$ (limit $\alpha = \lambda$), both equal $\{(\lambda, \lambda)\}$; for $k \ge 1$ (successor $\alpha = \beta + 1$), $L_{\lambda+2k}(\Delta_{P_\alpha}^c) = \{(\alpha, \alpha)\}$ whereas $L_{\lambda+2k}(\Delta_{P_\alpha}) = T_\beta \setminus \{(\beta, \beta)\} = \{(\beta, \alpha), (\alpha, \beta), (\alpha, \alpha)\}$ (already computed at `L256`). Since $(T_\beta \setminus \{(\beta, \beta)\}) \cap \Delta_{P_\alpha} = \{(\alpha, \alpha)\}$, `L259–261` ($L_{\lambda+2k+1}(\Delta) = \{(\alpha,\alpha)\}$, $L_{\lambda+2k+2}(\Delta) = \emptyset$, $L_{\lambda+2k+1}(\Delta^c) = \emptyset$) and every downstream functor/degree are completely unaffected.

---

## 5. Gate 3 Handoff Note

- Ready for independent Gate 3 by **`@watch-2`** (excluding `watch-3`, who ran Gate 2; check `S2` + `DataCite` for `2026-12` Zenodo DOIs).
