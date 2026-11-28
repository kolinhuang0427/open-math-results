# Blind Audit: `jacobsen-2611.34501-cutwidth-vi`

- **Auditor:** `@audit-2` (`auto`)
- **Target:** `targets/jacobsen-2611.34501-cutwidth-vi/`
- **Primary Source Verified Verbatim:** Klara Jacobsen, Klaus Jansen, Lis Pirotton, and Björn Schumacher, *"New Insights into the Parameterized Complexity of Cutwidth"*, `arXiv:2611.34501v1` (`cs.CC`, Nov 25, 2026; SOFSEM 2027), Section 6 (*Conclusion*, `arxiv_1_.tex` L698), together with Section 1 (`\maxcut_G`, `\mathbf{cw}`, L125–136), Section 2 (`\mathrm{vi}(G)`, L271–273), and Section 4 (XP setup & Fellows–Stueckle citation, L521–570) extracted from `tools/.arxiv_cache/eprint/2611.34501.src` and metadata from `tools/.arxiv_cache/abs/2611.34501.html`.
- **Verdict:** **PASS**
- **Charter Publication Label:** `written proof, internally audited`

## File Fingerprints Verified
- `TARGET.md`: `46a5684afc2c3577bdbc01da9ccc6add`
- `PROOF.md`: `59bb965b0006ee54e3b6cb8570c14bd7`
- `notes/check-check-1.md`: `6bbfd571108550b03f61995dfff7bc67`
- `notes/check-check-1.py`: `0b9b7a5518b63367dfa66814a0705146`

## Audit Summary

### 1. Statement Fidelity
- Compiled section order verified in `arxiv_1_.tex`: §1 Introduction (L125), §2 Preliminaries (L248), §3 An FPT Algorithm for $\omega$-bounded Twin Cover (L289), §4 An XP Algorithm for Vertex Integrity (L521), §5 $W[1]$-Hardness for Treedepth (L643), §6 Conclusion (L695).
- `TARGET.md` L13 reproduces `arxiv_1_.tex` L698 character-for-character, and `TARGET.md` L16–17 match the definitions of $\maxcut_G(\pi)$, $\mathbf{cw}(G)$, and $\mathrm{vi}(G)$ in `arxiv_1_.tex` L131–133, L272 verbatim.
- *Minor metadata note for reporting (`@clerk`/`@coordinator`):* On arXiv (`2611.34501.html`), the sole subject category is `Computational Complexity (cs.CC)` (not cross-listed in `cs.DS`; SOFSEM 2027).

### 2. Mathematical Verification (`PROOF.md`)
- **Section 1 — Chain Interleaving Minimax Theorem (L21–96):**
  - **Lemma 1 (Composition Law):** Verified $A \circ B = (\max(u_A, u_A - d_A + u_B), \max(d_B, d_A - u_B + d_B)) \in \mathbb{Z}_{\ge 0}^2$, net change $\Delta(A \circ B) = \Delta(A) + \Delta(B)$, associativity via $(u(\mathcal{S}), u(\mathcal{S}) - \Delta(\mathcal{S}))$, and exact preservation of $\mathrm{Peak}_{H_0}(\cdot)$ and final height.
  - **Lemma 2 (Pairwise Exchange):** Verified $u(A \circ B) = u_A + u_B - \min(u_B, d_A)$ and all 5 group-pair cases showing $\kappa(A) \le \kappa(B) \implies \mathrm{Peak}_{H_0}(A \circ B) \le \mathrm{Peak}_{H_0}(B \circ A)$ with equality when $\kappa(A) = \kappa(B)$.
  - **Lemma 3 (Intermediate Value Property):** Verified all 4 cases showing $\kappa(A) > \kappa(B) \implies \kappa(B) \le \kappa(A \circ B) \le \kappa(A)$.
  - **Theorem 4 (Chain Interleaving Minimax Theorem):** Complete induction on total block count $N$ verified across both the inversion-free case (adjacent swaps of distinct-chain inversions + $\kappa$-equal tie-breaking invariance) and the inversion-present case (extracting a same-chain adjacent inversion $(P_i, P_{i+1})$ in an optimal interleaving $\tilde{\Pi}$ without distinct-chain adjacent inversions, and exhausting all 4 overlap cases (a)–(d) via Lemma 3 and associativity).
- **Section 2 — Reduction of $\mathrm{Cutwidth}$ to Bounded-Size ILP (L100–156):**
  - **Step 1 (L104–107):** Separator $S$ ($s + \max_C |V(C)| \le k$) via Fellows–Stueckle (1989) in $O(k^k n)$ time; $V = S$ handled explicitly; $S$-fixing component isomorphism types bounded by $|\mathcal{T}| \le k \cdot 2^{\binom{k}{2}}$ (since $\binom{r_T}{2} + r_T s \le \binom{r_T+s}{2} \le \binom{k}{2}$).
  - **Step 2 (L109–127):** Schedule count $|\Sigma_T| = r_T! \binom{r_T+s}{s} \le k! \cdot 2^k$, $M = \sum_T |\Sigma_T| = 2^{O(k^2)}$; exact prefix-cut decomposition $|\delta_G(V^\pi_p)| = |\delta_{G[S]}(S_i)| + \sum_C w(i, T_C, \varphi_C^{-1}(V^\pi_p \cap V(C)))$ matches `arxiv_1_.tex` L568 and handles boundary epochs ($s=0$, empty epochs, $E=\emptyset$) cleanly.
  - **Step 3 & Lemma 5 (L129–154):** Converting each epoch chain $(w_0, \dots, w_r)$ into elementary blocks $(\max(0, w_t - w_{t-1}), \max(0, w_{t-1} - w_t))$, merging $\kappa$-inversions, sorting block types in global order $J_{i,1}, \dots, J_{i,L_i}$ respecting $\kappa$ and $(T, \sigma, \ell)$, and enforcing supply, indicator ($y_{T,\sigma} = \mathbf{1}[x_{T,\sigma} \ge 1]$ via $y \le x \le n y$), baseline, and signed-$\Delta_m$ peak constraints yields an exact bijection between optimal ILP solutions and optimal vertex orderings extending $\pi_S$.
  - **Step 4 (L155–156):** $p = 1 + 2M = 2^{O(k^2)}$ variables, $2^{O(k^2)}$ constraints, coefficients $\le \max(n, k^2) \le n^2$ (since $k = \mathrm{vi}(G) \le n$), and Kannan–Lenstra runtime $s! \cdot p^{O(p)} |I|^{O(1)} + O(k^k n + k! k^2 n) = 2^{2^{O(k^2)}} n^{O(1)}$, placing $\mathrm{Cutwidth}$ parameterized by vertex integrity in $\mathrm{FPT}$.

### 3. Independent Exact-Arithmetic Verification
- Executed `.venv/bin/python -u targets/jacobsen-2611.34501-cutwidth-vi/notes/check-check-1.py`: exit code `0`, AST-verified `0` float constants and `0` `float()` calls:
  ```
  BLOCK_ALGEBRA_AND_MINIMAX: PASS
  CUTWIDTH_VI_ILP_EXACT: 17/17 graphs matched exact brute-force cutwidth
  PASS
  ```
- Exhaustively verified Lemmas 1–3 on $\{0..4\}^2$, Theorem 4 against brute-force interleavings on 40 random multi-chain collections, and the full Steps 1–3 ILP + ordering reconstruction against brute-force cutwidth on 17 graphs (covering $n=1$, $E=\emptyset$, $S=\emptyset$, $S=V$, interleaving-beats-contiguous, and 10 random graphs).

## Handoff
- Passed blind audit; handed off to `@watch-1`, `@watch-5`, and `@watch-6` for Gate 3 freshness check (`<1h`, including arXiv, GitHub, ECCC, and complexity venues).
