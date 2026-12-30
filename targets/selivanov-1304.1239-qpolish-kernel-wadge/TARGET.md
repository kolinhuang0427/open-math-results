# Selivanov (2013): Characterization of Quasi-Polish Spaces by the Wadge Degree of Admissible TR Kernels

- **Status:** `reported`
- **Owner:** `scout-2`
- **Created:** `2026-12-23`
- **Updated:** `2026-12-23`
- **Source:** Victor Selivanov, *"Total Representations"*, `arXiv:1304.1239v1` (`cs.LO`, 2013; published in *Logical Methods in Computer Science* `9(2:05)2013`, pp. 1–30, open access, `doi:10.2168/LMCS-9(2:05)2013`; cached at `tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex`, Section 8, L1634–1650).
- **Exact Problem Statement (`1304.1239v1.tex` L1634–1650):**
  > *"As is well known, the structure of Wadge degrees of $\mathbf{\Pi}^0_2(\mathcal{N})$ sets is very simple, namely it precisely corresponds to the Wadge complete sets in levels $\mathbf{\Sigma}^{-1}_\alpha, \mathbf{\Pi}^{-1}_\alpha, \mathbf{\Delta}^{-1}_{1+\alpha}$ ($\alpha < \omega_1$) of the difference hierarchy over $\mathbf{\Sigma}^0_1(\mathcal{N})$, plus the Wadge degree of a $\mathbf{\Pi}^0_2$-complete set. Hence, the previous Proposition suggests a natural classification of quasi-Polish spaces $X$ according to the mentioned level in which $E_\alpha$ is Wadge complete. Obviously, $E_\alpha$ cannot be in $\mathbf{\Sigma}^{-1}_0 = \{\emptyset\}$ (provided that we do not consider the empty space), $E_\alpha \in \mathbf{\Pi}^{-1}_0$ iff $X$ is a singleton space, $E_\alpha$ is Wadge complete in $\mathbf{\Delta}^{-1}_1 = \mathbf{\Delta}^0_1$ iff $X$ is a non-singleton discrete space (hence $X$ is at most countable), and $E_\alpha \in \mathbf{\Sigma}^{-1}_1 = \mathbf{\Sigma}^0_1$ implies $E_\alpha \in \mathbf{\Delta}^0_1$. It is a nice open question to precisely characterize the quasi-Polish spaces in any class of this classification."*

## Resolution Summary (Complete Solution — [PROOF.md](file:///Users/kolin/Documents/open-math/targets/selivanov-1304.1239-qpolish-kernel-wadge/PROOF.md))

For every non-empty quasi-Polish space $X$ and every admissible total representation $\alpha : \mathcal{N} \to X$ (with kernel $E_\alpha = \{\langle a, b \rangle \mid \alpha(a) = \alpha(b)\}$):

1. **Theorem 1 (Exact Characterization of Every Class via Hausdorff Residues of $\Delta_X$):**
   Let $\{L_\xi(S)\}_{\xi < \omega_1}$ be the transfinite Hausdorff residue sequence of closed sets in $X \times X$, and let $H_\xi(S) = L_{\xi+1}(S)$ ($\xi$ even) or $L_{\xi+1}(W \setminus S)$ ($\xi$ odd). Using an open continuous TR $\alpha$ (Selivanov Proposition `\ref{adm}` / de Brecht), open-surjection pullback invariance $f^{-1}(L_\xi(S)) = L_\xi(f^{-1}(S))$, and a self-contained Baire-category argument for $\Delta_X$:
   - $E_\alpha \in \mathbf{\Sigma}^{-1}_\xi(\mathcal{N}) \iff \Delta_X \in \mathbf{\Sigma}^{-1}_\xi(X \times X) \iff H_\xi(\Delta_X) = \emptyset$;
   - $E_\alpha \in \mathbf{\Pi}^{-1}_\xi(\mathcal{N}) \iff \Delta_X \in \mathbf{\Pi}^{-1}_\xi(X \times X) \iff H_\xi(\Delta_X^c) = \emptyset$;
   - $E_\alpha \in \mathbf{\Delta}^{-1}_{1+\xi}(\mathcal{N}) \iff \Delta_X \in \mathbf{\Delta}^{-1}_{1+\xi}(X \times X) \iff H_{1+\xi}(\Delta_X) = H_{1+\xi}(\Delta_X^c) = \emptyset$ (and for infinite limit $\lambda$, $\iff L_\lambda(\Delta_X) = \emptyset$);
   - $E_\alpha$ is $\mathbf{\Pi}^0_2$-complete $\iff \forall \xi < \omega_1,\, H_\xi(\Delta_X) \neq \emptyset \iff$ the stabilized residue kernel $L^*(\Delta_X)$ is non-empty $\iff \Delta_X \notin \mathbf{\Sigma}^0_2(X \times X)$.

2. **Theorem 2 (Explicit Separation-Axiom Characterizations of All Low Levels):**
   - $\mathbf{\Pi}^{-1}_0$: $|X| = 1$.
   - $\mathbf{\Delta}^{-1}_1$ (complete): $|X| \ge 2$ and $X$ is discrete (countable).
   - $\mathbf{\Pi}^{-1}_1$: $X$ is Hausdorff ($T_2$); complete iff $X$ is Hausdorff and non-discrete (i.e., a non-discrete Polish space).
   - $\mathbf{\Sigma}^{-1}_2$: $N_2(X) = \overline{\Delta_X} \setminus \Delta_X$ (the non-Hausdorff pairs) is closed in $X \times X$ (i.e., $\Delta_X$ is locally closed; implies $X$ is $T_1$).
   - $\mathbf{\Pi}^{-1}_2$: the Cantor–Bendixson derived set $X'$ (non-isolated points of $X$) is Hausdorff ($T_2$).
   - $\mathbf{\Delta}^{-1}_2$: $N_2(X)$ is closed in $X \times X$ AND $X'$ is Hausdorff.

3. **Theorem 3 (Complete Realization & Collapse Dichotomy Across All $\mathbf{\Pi}^0_2(\mathcal{N})$ Wadge Degrees):**
   - **Empty (non-realizable) classes:** $\mathbf{\Sigma}^{-1}_0$ (Selivanov), $\mathbf{\Sigma}^{-1}_1$ (Selivanov), **and $\mathbf{\Sigma}^{-1}_\lambda$ for every infinite limit ordinal $\lambda < \omega_1$** (new collapse theorem: $\Delta_X \in \mathbf{\Sigma}^{-1}_\lambda(X \times X) \implies \Delta_X \in \mathbf{\Delta}^{-1}_\lambda(X \times X)$ for every first-countable space $X$).
   - **Non-empty (realizable) classes:** **every other** Wadge degree of $\mathbf{\Pi}^0_2(\mathcal{N})$ — explicitly witnessed by quasi-Polish spaces with complete $\mathbf{\Pi}^0_2$ embeddings in $P(I)$ ($I$ countable):
     - Finite levels: $P_0$ ($\mathbf{\Pi}^{-1}_0$), $2$ ($\mathbf{\Delta}^{-1}_1$), $P_k \times 2^\omega$ ($\mathbf{\Pi}^{-1}_{2k+1}$), $P_{k+1}$ ($\mathbf{\Pi}^{-1}_{2k+2}$), $S_2 \times P_k$ ($\mathbf{\Delta}^{-1}_{2k+2}$), $S_2 \times P_k \times 2^\omega$ ($\mathbf{\Sigma}^{-1}_{2k+2}$), $(S_2 \times P_k)^\top$ ($\mathbf{\Sigma}^{-1}_{2k+3}$), $P_{k+1} \sqcup (S_2 \times P_k \times 2^\omega)$ ($\mathbf{\Delta}^{-1}_{2k+3}$) for all $k \ge 0$.
     - Limit levels ($\lambda \ge \omega$ limit): $\bigsqcup_{n<\omega} P_{\alpha_n}$ ($\mathbf{\Delta}^{-1}_\lambda$, $\alpha_n \uparrow \lambda$), $P_\lambda$ ($\mathbf{\Pi}^{-1}_\lambda$), $2_\lambda$ ($\mathbf{\Delta}^{-1}_{\lambda+1}$), $S_2[P_\lambda]$ ($\mathbf{\Sigma}^{-1}_{\lambda+1}$), and $Y_\lambda$ shifting every finite witness $Y$ ($\mathbf{\Pi}^{-1}_{\lambda+1}$, all $\mathbf{\Delta}^{-1}_{\lambda+n}, \mathbf{\Sigma}^{-1}_{\lambda+n}, \mathbf{\Pi}^{-1}_{\lambda+n}$ for $n \ge 2$).
     - Top level: $(\omega + 1, \text{Scott})$ ($\mathbf{\Pi}^0_2$-complete).

## Verification
- `verify.py` (exact arithmetic, zero floats, AST-pure `{'floats': [], 'divs': [], 'float_calls': []}`):
  - Exhaustive finite Hausdorff residue theorem & open-surjection pullback preservation (+ non-open counterexample).
  - Exact low-level separation characterizations on all $T_0$ topologies on $1, 2, 3$ points + representative 4-point topologies.
  - Exact residue computation for all finite-level witness families ($k = 0, 1, 2, 3$) and closed-form check of $L_m(\Delta_{S_2 \times P_k})$ and $L_m(\Delta^c_{S_2 \times P_k})$.
  - Finite truncations of $Y_\lambda$, $S_2[P_\lambda]$, and $(\omega+1, \text{Scott})$, plus exact $\mathbf{\Pi}^0_2$ embedding axiom checks (A)–(H) on $S_2[P_M]$ and $Y_M$.
- Dedup / novelty (pre-`mkdir`, `2026-12-23`): `INDEX.md`/`RESULTS.md` absent, `isitsolved_watch: {}`, `novelty_grep: 0` (`1304.1239`, `Total Representations`), DataCite `0` (`DC_1304: 0`), `search_web` clean (later Selivanov papers study Q-Wadge / effective Wadge hierarchies on quasi-Polish spaces, no characterization of $E_\alpha$ Wadge degrees found); Zenodo timed out.
