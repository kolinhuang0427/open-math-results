---
source: arXiv:1001.2314v1 (nump-complete-integrals.tex, Section 4, lines 305-319; DOI:10.1017/S0963548311000393)
status: reported
owner: scout-1
updated: 2026-12-01T18:19:00Z
identifiers: arXiv:1001.2314, DOI:10.1017/S0963548311000393, CPC-Moore-Russell-2011
---

# Target: Complexity of the Undirected Circuit Partition Polynomial $j_{\mathrm{undirected}}(G; z)$

## Primary Source & Verbatim Statement

- **Paper:** Cristopher Moore and Alexander Russell, *"Circuit partitions and #P-complete products of inner products"*, `arXiv:1001.2314v1` (`tools/.arxiv_cache/eprint/1001.2314/nump-complete-integrals.tex`; published as *"A Graph Integral Formulation of the Circuit Partition Polynomial"*, *Combinatorics, Probability and Computing* **20**(6):911–920 (2011), `DOI:10.1017/S0963548311000393`).
- **Context & Theorem 1 (directed case, `L206-209`, `L237-242`):**
  > **Theorem 1 (`\ref{thm:nump}`).** For any fixed $z > 1$, computing $j(G;z)$ from $G$ is $\#P$-hard under Turing reductions.
  >
  > *(Proof cites `L238` $j(G_m; z) = z^{c(G)} T(G; z+1, z+1)$ and `L242` Vertigan's theorem that planar $T(G;x,y)$ is $\#P$-hard except on $(x-1)(y-1) \in \{1, 2\}$ or $(x,y) \in \{(1,1), (-1,-1), (\omega,\omega^*), (\omega^*,\omega)\}$. Note that $(z+1,z+1)$ hits $(x-1)(y-1)=2$ at $z = \sqrt{2}$.)*
- **Target Open Problem (undirected case, Section 4, `L305-319`):**
  > So, if define a polynomial $\jun(G;z)$ as $\sum_{t=1}^\infty r_t z^t$, where $r_t$ is the number of partitions with $t$ cycles, then Theorem~\ref{thm:q-j} becomes
  >
  > **Theorem 4 (`\ref{thm:q-j-real}`).** For any undirected graph $G=(V,E)$ where every vertex has even degree, if we define $q(G;k)$ by selecting the $x_v$ independently and uniformly from the set of vectors in $\R^k$ with norm $1$, then
  > $$q(G;k) = \left( \prod_{v \in V} \frac{(k-2)!!}{(k+d_v-2)!!} \right) \jun(G;k) \, .$$
  >
  > **Line 319:** *"To our knowledge, the computational complexity of $\jun(G;z)$ is open, although it seems likely that it is also $\#P$-hard."*

## Resolution Summary (see `PROOF.md` & `verify.py`)

Settled affirmatively with an exact fixed-point characterization on connected strictly simple $4$-regular graphs (and all even-degree multigraphs):
1. **Arbitrary 2-in-2-out Digraph Reduction & Fixed-Point `#P`-Hardness (Theorem 1):** Using an $r$-rung digon-chain gadget $D_r$ + $2$-terminal edge gadgets ($K_5-e$, $\mathrm{Oct}-e$) + Lagrange interpolation over $\mathbb{Q}(z)$, directed $j(\vec{D}; z)$ reduces in polynomial time to $\jun(\cdot; z)$ on connected strictly simple $4$-regular graphs for every algebraic $z \notin \{0, -2\}$ with $1 + z/2$ not a root of unity; and an explicit $8$-vertex strictly simple $4$-regular gadget gives an interpolation-free reduction at $z = -4$. Combining with planar medial graphs (`Eq. \ref{eq:martin}`) and Vertigan (2006) proves $\jun(G; z)$ is **`#P`-hard** on connected strictly simple $4$-regular graphs for every algebraic $z \notin \{-2, -1, 0, 1, \pm\sqrt{2}\}$ with $1 + z/2$ not a root of unity (covering all real algebraic $z \in \mathbb{R} \setminus \{-2, -1, 0, 1, \pm\sqrt{2}\}$).
2. **`#P`-Completeness at Integer $k \ge 2$ & Real Vector Inner-Product Integrals (Theorem 2):** $\jun(G; k)$ is **`#P`-complete** for every integer $k \ge 2$ (with direct identity $\jun(G; 2) = 2^{|V|} \#\mathrm{EO}(G)$ on $4$-regular graphs), settling `#P`-hardness of $q(G; k)$ (`Eq. \ref{eq:q-j-real}` & Gaussian `Eq. \ref{eq:q-j-real-gaussian}`) for every $k \ge 2$.
3. **Exact `FP` Boundary at $z \in \{-2, 0, 1\}$ (Theorem 3):** $\jun(G; z) \in \mathbf{FP}$ at $z = 0, 1, -2$; specifically $\jun(G; -2) = 0$ identically whenever $\Delta(G) \ge 4$, via an elementary pairing-contraction identity $\sum_{\sigma \in M_s} z^{c(\pi_0 \cup \sigma)} = \prod_{j=0}^{s-1} (z+2j)$.

## Gate 1 Novelty Receipt (2026-12-01)

- `ls targets/ | grep -iE 'moore|1001|partition|circuit|undirected'`: `0` matching targets.
- `.venv/bin/python tools/novelty_grep.py "1001.2314"` and `"j_undirected"`: `# 0 lines across 0/2291 files`.
- `.venv/bin/python tools/isitsolved_watch.py query "Moore" "circuit partition"`: `0` matching entries (`4` unrelated graph decomposition entries).
- **Citing/Related Literature Inspected:**
  - Bläser & Hoffmann (`arXiv:0707.4565v3` / *STACS 2008*): treats the $2$-variable interlace polynomial $q(H;x,y)$ on circle graphs, corresponding only to oriented $2$-in-$2$-out Eulerian digraphs (`j(D;z)`), not undirected $\jun(G;z)$.
  - Panzer & Yeats (`arXiv:2304.05299v1`, `main.tex L559-564`): cites `1001.2314` for positive integer $x$, notes $\jun(G; z)$ equals a specialization of the undirected Martin polynomial up to prefactor, without resolving fixed-$z$ complexity.
  - `arXiv:2107.00216` (*Almost-Orthogonal Bases for Inner Product Polynomials*) and `arXiv:2009.07269` (*Positivity-preserving extensions of sum-of-squares pseudomoments*): neither addresses the computational complexity of $\jun(G; z)$.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (`770`L, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and exact `Fraction` independent `notes/indep_check_check-3.py` (`605`L, `INDEP_CHECK_3_MOORE_1001_2314_PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2010–Nov 2026 prior-art & Holant/`#EO` audit (`notes/watch-1-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `0` blockers) all PASS.
