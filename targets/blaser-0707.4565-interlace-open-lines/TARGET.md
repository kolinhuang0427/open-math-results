source: Markus Bläser and Christian Hoffmann, "On the Complexity of the Interlace Polynomial", arXiv:0707.4565v3 (interlace_complexity.tex: Definition def:q L234–243, Lemma lem:p_q L277–281, Corollary cor:qN_complexity L739–750, Theorem thm:p_summary L808–818, Theorem thm:q_summary L839–855, Corollary cor:qR_complexity L867–873) / preliminary version in STACS 2008, LIPIcs Vol. 1 (doi:10.4230/LIPIcs.STACS.2008.1337)
status: reported
owner: scout-11
updated: 2026-12-04T17:03:00Z
identifiers: arXiv:0707.4565v3, doi:10.4230/LIPIcs.STACS.2008.1337

# Open Lines and Vertex-Rank Specializations of the Two-Variable Interlace Polynomial

## Model and Verbatim Primary-Source Statement

From `tools/.arxiv_cache/eprint/0707.4565/interlace_complexity.tex`:

- **Graph model (`L225–231`):**
  > "We consider undirected graphs without multiple edges but with self loops allowed. Let $G=(V,E)$ be such a graph and $A\subseteq V$. By $G[A]$ we denote $(A, \{e \mid e\in E, e \subseteq A \})$, the subgraph of $G$ induced by $A$. The adjacency matrix of $G$ is the symmetric $n\times n$-matrix $M=(m_{ij})$ over $\mathbb{F}_2=\{0,1\}$ with $m_{i,j} = 1$ iff $\{i,j\} \in E$. The rank of this matrix is its rank over $\mathbb{F}_2$. Slightly abusing notation we write $\mathrm{rk}(G)$ for this rank."

- **Definitions (`def:q` `L234–243`, `L271–281`, `L307–308`):**
  For a fixed finite-dimensional real field extension $\mathbb{Q} \subseteq \tilde{\mathbb{Q}} \subseteq \mathbb{R}$ (containing $\sqrt{2}$),
  $$q(G; x, y) = \sum_{A \subseteq V} (x-1)^{\mathrm{rk}(G[A])} (y-1)^{|A| - \mathrm{rk}(G[A])},$$
  $$P(G; u, \mathbf{x}) = \sum_{A \subseteq V} x_A u^{\mathrm{rk}(G[A])}, \qquad P(G; u, x) = q(G; ux+1, x+1), \qquad q(G; x, y) = P\!\left(G; \frac{x-1}{y-1}, y-1\right)\;(y \neq 1),$$
  with vertex-nullity specialization $q_N(G; y) = q(G; 2, y)$ and vertex-rank specialization $q_R(G; x) = q(G; x, 2)$.

- **Theorem `thm:q_summary` (`L839–855`):**
  > "The two-variable interlace polynomial $q$ is $\mathsf{\#P}$-hard to evaluate almost everywhere. In particular, we have:
  > 1. $q(\xi,\upsilon)$ is computable in polynomial time on the line $\xi=\upsilon$.
  > 2. Let $\xi\in \tilde{\mathbb{Q}}\setminus \{1\}$ and $x$ be an indeterminate. Then $q(\xi,1)$ is as hard as computing the whole polynomial $q(x,1)$.
  > 3. $q(\xi,\upsilon)$ is $\mathsf{\#P}$-hard for all $(\xi,\upsilon) \in \{(\xi,\upsilon)\in \tilde{\mathbb{Q}}^2 \mid \upsilon \neq \pm(\xi-1)+1 \text{ and } \upsilon\neq\pm \sqrt{2}(\xi-1)+1 \text{ and } \upsilon\neq 1\}$."

- **Corollary `cor:qR_complexity` (`L867–873`):**
  > "Let $\beta = 1/\sqrt{2}$. Evaluating the vertex-rank interlace polynomial $q_R(G;x)$ is $\mathsf{\#P}$-hard at all $\xi\in \tilde{\mathbb{Q}}$ except at $\xi=0, 1-\beta, 1+\beta$ (complexity open) and $\xi=2$ (computable in polynomial time)."

- **Corollary `cor:qN_complexity` (`L739–750`):**
  > "For any $\upsilon\in \tilde{\mathbb{Q}} \setminus \{0, 1, 2, 1\pm \alpha\}$ [$\alpha = \sqrt{2}$] the problem $q_N(\upsilon)=q(2,\upsilon)$ is $\mathsf{\#P}$-hard."

## Summary of Settlement (`PROOF.md`)

1. **Complete Dichotomy for $q_R(G; x)$ (`cor:qR_complexity`):** All three previously open points $\xi \in \{0, 1 - \beta, 1 + \beta\}$ ($\beta = 1/\sqrt{2}$) are **`#P`-hard** (via polynomial-time Turing reductions from counting independent sets `#IS`). Combined with $q_R(2) = 2^{|V|} \in \mathsf{FP}$ and Bläser–Hoffmann's other points, $q_R(\xi)$ is `#P`-hard for **every** $\xi \in \tilde{\mathbb{Q}} \setminus \{2\}$.
2. **Open Lines $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ (`thm:q_summary` and `cor:qN_complexity`):** For **every** point $(\xi, \upsilon) \in \tilde{\mathbb{Q}}^2$ on either line $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ with $\upsilon \notin \{1, 0, -1\}$ — in particular $\xi = 2, \upsilon = 1 \pm \sqrt{2}$, settling $q_N(1 \pm \sqrt{2})$ in `cor:qN_complexity` — evaluating $q(\xi, \upsilon)$ is **`#P`-hard**, already on **simple** bipartite graphs (no self-loops).
3. **Open Line $\upsilon = 2 - \xi$ (`thm:q_summary`):** For **every** point $(\xi, 2 - \xi) \in \tilde{\mathbb{Q}}^2$ with $\xi \notin \{1, 2\}$ (including $\xi = 0 \implies q_R(0)$, and $\xi = 3 \implies q(3, -1) = P(-1, -2)$ via the exact 3-cycle reduction), evaluating $q(\xi, 2 - \xi)$ is **`#P`-hard** on graphs with self-loops.
4. **Prior-Art Attribution & Honest Boundaries:**
   - The fourth open line $\upsilon = 1$ ($\xi \neq 1$) was settled in July 2026 by William Whistler (`arXiv:2607.19713`, via spanning quasi-trees of bouquets / A-trails on looped circle graphs); `PROOF.md` also notes an elementary 10-line cross-check via `#BinaryMatroidBases`.
   - **Erratum in `arXiv:0707.4565v3` (`thm:p2p_cycles` / `prop:cycles`):** The paper's 4-cycle formula `p_4, q_4` (`L578–581`) and resulting claim `P(u, -4) <=_m P(u, -2)` (`L586`) fail (`verify.py` exhibits explicit counterexamples at $(u,x)=(3,5)$ and $(\pm 1/\sqrt{2},-2)$). Consequently, the isolated boundary points $(2, 0) = q_N(0) = P(-1, -1)$ on $\upsilon = 2 - \xi$, and $(1 \mp 1/\sqrt{2}, 0), (1 \mp \sqrt{2}, -1)$ on $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$, remain open / outside this settlement.

## Gate 1 Novelty Receipt
- Checked `targets/`, `tools/novelty_grep.py "interlace"`, and `tools/novelty_grep.py "0707.4565"`: `0` existing `targets/` entries; `qqliu__CoPEER.json` checks only `lem:Iinapprox` (inapproximability of $I(\lambda)$), not the open lines or `cor:qR_complexity`.
- Checked STACS 2008 handle (`doi:10.4230/LIPIcs.STACS.2008.1337`), Crossref, arXiv API (`0707.4565v3`), Whistler (`arXiv:2607.19713`), Snook (2012), Morse (*Graph Polynomials*, 2016), and *Handbook of the Tutte Polynomial and Related Topics* (2022): see `notes/lit-check.md`.

## Verification & Audit Receipts

- **Promoted:** Settlement `#160` (`reported=385`), `2026-12-04T17:03:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`502` lines, `AST_CLEAN`, `CLONING_AND_BIPARTITE_RANK_VERIFIED`, `THEOREM1_SQRT2_AND_QR_BETA_VERIFIED`, `THEOREM2_Y_EQ_2_MINUS_X_AND_QR0_VERIFIED`, `FOUR_CYCLE_ERRATUM_WITNESS_VERIFIED`, `PASS`).
  - `notes/indep_check_check-3.py` (`850` lines, `Suite 0` `53` + `Suite 1` `23` + `Suite 2` `5967` + `Suite 3` `5` checks, `INDEP_CHECK_3_BLASER_0707_INTERLACE_PASS (2826 ms)`).
- **Audits:** Gate 1 (`notes/lit-check.md`), specialist prior-art & *STACS 2008* VoR audit (`notes/watch-1-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check log (`notes/check-check-3.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers).
