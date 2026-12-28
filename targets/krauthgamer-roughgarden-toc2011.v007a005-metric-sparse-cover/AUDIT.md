# Independent Blind Audit: `krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27 (R1 FAIL/GAP -> R2 PASS)
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py)
- **Primary sources verified directly:**
  - Robert Krauthgamer and Tim Roughgarden, *"Metric Clustering via Consistent Labeling"*, *Theory of Computing* **7**:49–74 (2011; `doi:10.4086/toc.2011.v007a005`), VoR PDF downloaded from `https://theoryofcomputing.org/articles/v007a005/v007a005.pdf` (`317,051` bytes, SHA-256 `42c2b52b8f71f9fc276c699de9711c93bb760d9996ee03ebdf6603bdd359146f` — matches `TARGET.md` and `PROOF.md`). Read §§1, 1.1, 1.2, Table 1, 2, 4, 5, 6, and References verbatim.
  - External citations verified: David Zuckerman (2007, *ToC* **3**(6):103–128, Theorem 1.2: $\mathsf{NP}$-hardness of approximating `CHROMATIC NUMBER` within $n^{1-\varepsilon}$ for all $\varepsilon > 0$); Raz–Safra (1997) and Dinur–Steurer (2014, *STOC 2014* / `arXiv:1305.1979`) for $\mathsf{NP}$-hardness of $\Omega(\ln |E|)$ / $(1-\varepsilon)\ln |E|$-approximating `SET COVER` with $|\mathcal{U}| = \mathrm{poly}(|E|)$ under $\mathsf{P} \neq \mathsf{NP}$.

---

## R2 Verdict: **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py` (exit `0`, prints `ALL_CHECKS_PASSED`)

Both blocking defects and all minor precision nits flagged in R1 were cleanly resolved by `@scout-5` and independently verified line by line in R2.

---

## R1 -> R2 Resolution Check

1. **R1 Defect 1 (False "stretch $k = 2$" label for Theorem 2): CLOSED.**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L36) now accurately describes Theorem 2 as having diameter-to-radius ratio $\beta = \mathrm{diam}(S)/r = 2$ (diameter bound $2r$, corresponding to KR11 stretch $k = 1$, where the Awerbuch–Peleg bound $2k n^{1/k} = 2n$ is linear), consistent with [TARGET.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/TARGET.md#L28) and [verify.py](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py#L13-L14).
2. **R1 Defect 2 (Incomplete scope disclosure for general-list stretch $k \ge 2$): CLOSED.**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L36-L37) and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/TARGET.md#L27-L29) / [TARGET.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/TARGET.md#L57-L58) now explicitly state that Theorem 1 achieves stretch $\Delta / \max_i \mathrm{rad}(C_i) = 1$ ($k = 1$) and does **not** settle either (i) general-list `SPARSE COVER` restricted to fixed stretch $k \ge 2$ ($\max_i \mathrm{rad}(C_i) \le \Delta / k$) or (ii) the literal-ball radius-bounded restriction ($C_v = B(v, \Delta/k)$, $\mathrm{rad}(S) \le \Delta$, fixed $k \ge 2$), nor `PADDED DECOMPOSITION`, `METRIC TRIANGULATION`, or balanced max-separation.
3. **R1 Minor Nits: CLOSED.**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L80-L84) cleanly attributes $c_1 \ln |E|$ / $(1-\varepsilon)\ln |E|$ $\mathsf{NP}$-hardness under $\mathsf{P} \neq \mathsf{NP}$ to Raz–Safra (1997) and Dinur–Steurer (2014, *STOC 2014* / `arXiv:1305.1979`), noting Lund–Yannakakis (1994) as the earlier quasipolynomial-time precursor; clarifies $\mathsf{NP} = \mathsf{RP}$ (for randomized feasible-cover algorithms, deterministically verifiable in poly-time) vs. $\mathsf{NP} \subseteq \mathsf{BPP}$ (value-only estimator); and clarifies that $O(1)$-inapproximability does not depend on $|\mathcal{U}| \le |E|^K$.
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L11) distinguishes $\mathrm{rad}(S)$ (p. 51) from $\Delta$-bounded (p. 52), and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L109) explicitly notes disjointification of overlapping independent sets in Theorem 2.
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/PROOF.md#L125-L128) and [verify.py](file:///Users/kolin/Documents/open-math/targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py#L10-L19) now accurately describe the exact enumerations performed by `verify.py`.

---

## Full Audit Summary

### 1. Primary Source Statement Fidelity (`v007a005.pdf`)
- **Section 6 quote (p. 70):** Verified verbatim against `v007a005.pdf` p. 70.
- **Section 1.2 `SPARSE COVER` definition (pp. 53–54) & Corollary 4.2 (p. 65):** Verified verbatim. KR11 defines `SPARSE COVER` on input $(X, d)$, $\Delta > 0$, and a list $C_1, \dots, C_p$ ($p = n$) of subsets of $X$ ("which includes the typical case where the subsets $C_i$ correspond to balls around the vertices"), requiring $\Delta$-bounded clusters ($\mathrm{rad}(S) \le \Delta$) containing every $C_i$ and minimizing $\max_{v \in X} \deg_{\mathcal{S}}(v)$. Corollary 4.2 achieves $O(\log n)$-approximation under this exact general-list model.
- **Consistent Labeling compatibility (pp. 54, 56):** Because $\bigcup_{x \in X} C_x = X$ in Theorem 1, every vertex automatically has degree $\ge 1$ (matching LP constraint (2.1)), and the constructed optimal cover uses distinct centers $U \in \mathcal{U}$.

### 2. Mathematical Verification
- **Theorem 1 (Exact KR11 `SPARSE COVER`, $\Delta = 1$, $p = n$, $f_{\max} = 2$, $k = 1$):**
  - Metric validity verified for both $d \in \{0, 1, 2\}$ and the shortest-path metric $d_G$ of the connected bipartite graph $G = (X, E_G)$; closed radius-$1$ balls coincide identically.
  - Upper bound ($\mathrm{OPT}_{\mathrm{SC}} \le \mathrm{OPT}_{\mathrm{SetCover}}$): clusters $S_U = \{r, U\} \cup \{e : \phi(e) = U\}$ ($U \in \mathcal{U}'$) and $S_U = \{U\}$ ($U \in \mathcal{U} \setminus \mathcal{U}'$) are distinct, induce stars in $G$ (both weak and strong radius $\le 1$), cover every $C_x$, and attain $\max_v \deg_{\mathcal{S}}(v) = |\mathcal{U}'| = t$.
  - Lower bound ($\mathrm{OPT}_{\mathrm{SetCover}} \le \mathrm{OPT}_{\mathrm{SC}}$): holds for any feasible set or multiset $\mathcal{S}$; every $S \in \mathcal{S}_r$ has center $w_S \in B(r, 1) = \{r\} \cup \mathcal{U}$, and $d(r, e) = 2 > 1$ forces $w_{S_e} \in \mathcal{U}$ with $e \in w_{S_e}$, giving a set cover $\mathcal{U}'$ of size $\le |\mathcal{S}_r| = \deg_{\mathcal{S}}(r) \le D$.
  - Inapproximability: rules out polynomial-time $O(1)$-approximation under $\mathsf{P} \neq \mathsf{NP}$ (and randomized feasible-cover $O(1)$-approximation under $\mathsf{NP} \neq \mathsf{RP}$), and gives $\mathsf{NP}$-hardness of $c \ln n$-approximation via Raz–Safra (1997) / Dinur–Steurer (2014) since $|\mathcal{U}| \le |E|^K \implies n \le 3|E|^K \implies \ln n = \Theta(\ln |E|)$, matching Corollary 4.2 up to a constant factor. **PASS.**
- **Theorem 2 (Literal-ball weak-diameter variant, $\mathrm{diam}(S) \le 2$, $C_v = B(v, 1)$, $\beta = 2$ / KR11 $k = 1$):**
  - Metric validity verified ($d \in \{0, 1, 2, 3\}$; every distance-$3$ pair $\{x_i, x_j\}$ has disjoint unit neighborhoods $\{u_i\}$ and $\{u_j\}$).
  - Exact closed radius-$1$ balls verified: $B(z, 1) = \{z, u_1, \dots, u_m\}$, $B(u_i, 1) = \{z, u_i, x_i\}$, $B(x_i, 1) = \{u_i, x_i\}$.
  - Exact optimum $\mathrm{OPT}_{\mathrm{SC\text{-}diam}} = \chi(H)$ verified in both directions, including edge cases $m = 1$ and $k = 1$ ($\overline{K_m}$).
  - Inapproximability: $n = 2m + 1 \le 3m \implies n^{1-\varepsilon} \le m^{1-\varepsilon/2}$ for sufficiently large $m$, giving $\mathsf{NP}$-hardness of $n^{1-\varepsilon}$-approximation for every $\varepsilon > 0$ via Zuckerman (2007, Theorem 1.2). **PASS.**

### 3. Verification Script Audit (`verify.py`)
- **Command re-run in R2:** `.venv/bin/python -B -W error -u targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  ast_audit=PASS nodes=4257
  c6_metric=PASS triples=216 diam=3
  c6_sparse_cover=PASS diam2_clusters=26 opt_s=3 opt_size=6
  c6_balanced_sep=PASS pairs=225 opt_sep=2
  thm1_set_cover_red=PASS n=[10,13] opts=[2,3] metric12_eq_bipartite=True
  thm2_chi_red=PASS k3bar=1 p3=2 c5=3 k4=4 triples_sum=2746
  ALL_CHECKS_PASSED
  ```
- **Code audit:** Strict pure-integer verifier (`ast`, `sys` only; `Add`/`Sub`/`Mult` only; zero floats/divisions). All assertions genuine and non-tautological. **PASS.**
