# Complete Proof: Maximum Independent Set on General $B_1$-EPG Graphs is FPT

- **Target:** `targets/bougeret-1510.00598-b1epg-mis-fpt`
- **Primary source:** Marin Bougeret, Stéphane Bessy, Daniel Gonçalves, and Christophe Paul, *"On independent set on B1-EPG graphs"*, `arXiv:1510.00598v1 [cs.DS]` (2015-10-02; *WAOA 2015*, `DOI:10.1007/978-3-319-28684-6_14`); extended journal version with Steven Chaplick, *Discrete Applied Mathematics* **278**:62–72 (May 2020), `DOI:10.1016/j.dam.2019.10.019`, HAL `lirmm-03027587`.
- **Result:** **Maximum Independent Set (parameterized by solution size $k$) on general 4-shape $B_1$-EPG graphs (given a $B_1$-EPG representation) is in $\mathsf{FPT}$, solvable constructively in time $2^{O(k^3)} \cdot n^2$.**
- **Status label:** `written proof, tested on all lemmas and adversarial instances by exact zero-float computation (notes/n3-atk-2-verify.py); pending independent audit and Gates 2–3`. (Not peer review.)
- **Author:** `n3-atk-2` · **Timestamp (UTC):** `2026-12-29`

---

## 1. Exact Primary-Source Statement & Model

From `tools/.arxiv_cache/eprint/1510.00598_unpacked/mis_epg_arxiv.tex`:

- **Model (L122–134):** For a $B_1$-EPG graph $G = (V, E)$, a representation $\langle \mathcal{P}, \mathcal{G} \rangle$ assigns each vertex $v \in V$ a simple path $P_v$ on a rectangular grid $\mathcal{G} = \mathbb{Z}^2$ having **at most $1$ bend**, so that $\{u, v\} \in E$ iff $P_u$ and $P_v$ share at least one grid edge (crossing at a grid vertex does not create an edge). Verbatim (L128–129):
  > Thus, given an EPG-representation, the objective of the MIS is to find the largest set of paths that do not share a common grid edge.
- **Abstract (L102–106; verified identical in HAL `lirmm-03027587` for the *DAM* 2020 journal version):**
  > Finally, we show that MIS is FPT in the standard parameterization on $B_1$-EPG restricted to only three shapes of path, and $W_1$-hard on $B_2$-EPG. The status for general $B_1$-EPG (with the four shapes) is left open.
- **Section `sec:param` (L838–840; likewise Intro L269–271):**
  > In this section we prove that MIS is FPT on $B_1$-EPG restricted to only three shapes of paths, and $W_1$-hard on $B_2$-EPG graphs. The status for general $B_1$-EPG (with the four shapes) is left open.

**Exact decision/search statement settled:** Given a collection $\mathcal{P}$ of $n \ge 0$ simple paths in $\mathbb{Z}^2$ each having at most $1$ bend (using all four L-shapes $\llcorner, \ulcorner, \lrcorner, \urcorner$ as well as $0$-bend horizontal/vertical segments, and even degenerate $0$-edge single-vertex paths, with arbitrary integer endpoint coordinates and possible duplicates) and an integer $k \ge 0$, decide whether $\mathrm{OPT}(\mathcal{P}) \ge k$ (note: L250 and L832 of `mis_epg_arxiv.tex` contain the minor typo `OPT \le k`, while L1208 states `OPT \ge k` and L128 defines maximizing edge-disjoint paths), and return $k$ distinct pairwise edge-disjoint paths of $\mathcal{P}$ when one exists.

*Model scope note:* Exactly as in Theorem `thm-FPT` of `mis_epg_arxiv.tex` (L1207–1210) and Epstein–Golumbic–Morgenstern's 4-approximation cited therein, the $B_1$-EPG representation $\langle \mathcal{P}, \mathcal{G} \rangle$ is given in the input (per L128–129). Computing a $B_1$-EPG representation from an abstract graph is NP-hard, so the representation-free variant is outside the problem definition of L128–129 and is not claimed here.

---

## 2. Gate 1 Freshness Receipt (`2026-12-29T20:28Z`)

- **Local repository snapshots (`tools/novelty_grep.py` across 1,179 files, `tools/isitsolved_watch.py`, `grep` over `watch/snapshots/`):**
  - `"1510.00598"` → `0` hits; `"B1-EPG"` → `0` hits; `"Bougeret"` → `1` unrelated hit (`bougeret-dmtcs1331-bmva-no-poly-kernel`, IIS-C-6692); `"EPG"` → `23` lines across 16 files: only `arXiv:2612.25918v1` (2026-12-16, Sun–Xu–Yang, *Recognizing $B_k$-EPG graphs and bipartite $d$-interval graphs*, recognition only, not MIS) plus substring matches (`repGraph_eq`, base64/hashes); `"Chaplick"` → only `2612.40639v1` (*3-Colouring on graphs of diameter 2*).
  - `isitsolved_watch.py query "1510.00598"` → `{}`; query `"EPG"` → `1` unrelated claim (`IIS-C-7766`, claw-free $B_2$-EPG).
- **GitHub competing collections:**
  - `github.com/lluiseriksson` repo search (`epg`, `bougeret`, `b1-epg`, `1510`) → `0` hits each; `independent` → `19` unrelated repos (none on EPG).
  - `github.com/BoundlessResearch/OpenProblems` full recursive `main` tree (`16,292` entries, `truncated=False`) → `0` hits for `epg`, `1510`, `bougeret`, `bessy`.
- **arXiv API (`2026-12-29T20:28Z`):** `id_list=1510.00598` → `1510.00598v1` (unchanged); `all:"B1-EPG" AND all:"independent set"` → only `1510.00598v1`; `all:"EPG" AND (all:"FPT" OR all:"W[1]" OR all:"parameterized")` → `1510.00598v1` and `2203.07401v1` (*Multi-Parameter Analysis of Finding Minors and Subgraphs...*, unrelated); recent `B1-EPG` / `single-bend` + `grid` → newest is `2106.05312v1` (block-cutpoint trees).
- **Zenodo API:** `q=1510.00598` → `0`; `q="B1-EPG" bougeret` → `6` false-positive non-graph-theory hits.
- **CrossRef / OpenCitations v2 / Semantic Scholar:**
  - CrossRef: `10.1016/j.dam.2019.10.019` `is-referenced-by-count=6`; `10.1007/978-3-319-28684-6_14` `is-referenced-by-count=2`.
  - OCv2 on *DAM* 2020: `4/4` (`s00453-025-01329-5`, `978-3-030-61792-9_49`, `s00373-023-02670-8`, `978-3-031-27051-2_25` — all distinct from $B_1$-EPG MIS FPT).
  - Semantic Scholar on `ARXIV:1510.00598` and `DOI:10.1007/978-3-319-28684-6_14`: `14` citations total (newest 2023 *PTAS for Independent Packing Problems*, 2022 Aravind–Saxena *Parameterized Complexity of Path Set Packing* `arXiv:2209.08757` — abstract checked, general path set packing with no mention of EPG/bend; 2021 *k-Lizards*; 2020 *Hardness and approximation for L-EPG and B1-EPG*; etc.; `DOI:10.1016/j.dam.2019.10.019` returned 404 on S2).
  - HAL `lirmm-03027587`: HTTP 200; abstract confirms verbatim that general 4-shape $B_1$-EPG MIS remains open in *DAM* 2020.
- **Web search:** Queries across `"B1-EPG"`, `"edge intersection graphs of paths on a grid"`, `"single-bend"`, `"1-bend"`, `"four shapes"`, `"Chaplick"`, `"lluiseriksson"`, `"OpenProblems"`, `"independent set"`, `"FPT"`, `"W[1]-hard"`, `"parameterized"`, `2024..2026` returned `0` resolutions.
- **Honest residuals:** OpenAlex API returned HTTP `429` (daily IP rate limit; `lit-step0-watch-3.md` earlier noted `OA W2985992907` had `2026:3` citing records); full body of paywalled *DAM* 2020 PDF and full `.tex` of `arXiv:2209.08757v3` were not downloaded; a Gate 2/3 watch check should resolve `OA 2026:3` when the limit resets.

---

## 3. Main Theorem and Overview

**Theorem 1.** *There is a deterministic algorithm that, given a $B_1$-EPG representation $\mathcal{P}$ of $n \ge 1$ paths on $\mathbb{Z}^2$ (allowing all four L-shapes and $0$-bend paths) and an integer $k \ge 0$, decides in time $2^{O(k^3)} \cdot n^2$ (plus the initial $O(n \log n)$ coordinate comparisons to compress arbitrary integer coordinates) whether $\mathcal{P}$ contains $k$ distinct pairwise edge-disjoint paths, and outputs such a set if one exists. Consequently, $\mathrm{MIS}$ on general $B_1$-EPG graphs is in $\mathsf{FPT}$ parameterized by solution size $k$.*

**Why the proof works (three-stage architecture):**
1. **Anchoring & Mirsky chain decomposition (Section 4):** After computing a greedy maximal independent set $A$ of size $\le k - 1$, every path lies on an anchored row in $R_A$ or an anchored column in $C_A$, partitioning $\mathcal{P}$ into $\mathcal{P}_{HV}$ (both anchored), $\mathcal{P}_H$ (only row anchored), and $\mathcal{P}_V$ (only column anchored), with **no** collisions between $\mathcal{P}_H$ and $\mathcal{P}_V$. Considering a solution $S^*$ of size $k$ minimizing total anchored-arm length $\Phi(S)$, any path in $\mathcal{P}_H$ with at least $k$ strictly more advantageous unanchored-corner columns can be greedily swapped to strictly decrease $\Phi$ (avoiding the $\le k - 1$ columns of $S^* \setminus \{P\}$). The surviving paths have anti-monotone chain height at most $k$, so Mirsky's theorem splits the entire instance into at most $12k^2$ **monotone chains** along which both anchored-axis endpoints are monotone, and within each constant unanchored-coordinate block the orthogonal arm endpoint is also monotone.
2. **Exact reduction to `Block2SAT-CSP` (Section 5):** Guessing a $k$-multiset of chains and the relative orderings of paths on shared anchored lines and of unanchored coordinates reduces the problem to $2^{O(k \log k)}$ instances of a $k$-variable CSP (`Block2SAT-CSP`) with total domain size $N \le kn$. Every collision constraint except facing vertical (resp. horizontal) arms on a **shared** unanchored column (resp. row) is a global monotone inequality $f(x_i) \le g(x_j)$ (which reduces to 2-SAT via order encoding). The remaining shared-column collisions include non-majority relations (specifically $\llcorner$ facing $\ulcorner$, and $\lrcorner$ facing $\urcorner$, where the intra-block inequality reverses direction relative to the global order), which sit strictly inside contiguous **block-equality** components $b_i(x_i) = b_j(x_j)$.
3. **Solving `Block2SAT-CSP` in $2^{O(k^3)} N^2$ time (Section 6):** Crucially, every blocked variable carries only a **single** monotone block partition (its unique corner column or row). First, we project out all unblocked variables via 2-SAT implication-graph transitive closure in $O(k^2 N^2)$ time (Step A). Next, a **Three-Way Monotone Lifting Lemma** branches on each inter-component constraint as either block-separated (pure 2-SAT on block indices, dropping all sub-block coupling) or block-overlapping (where disjointness of adjacent monotone block images uniquely determines one component's block index as a monotone function of the other's!). Contracting strongly connected components (reversing variable domains when a cycle bijection is order-reversing), breaking multi-sink diamonds, and lifting cross-tree separated constraints reduce the components into disjoint in-trees whose roots interact solely by monotone 2-SAT (Steps B and B2.1–B2.3). For each tree root $s$ and each root block $c^*$, fixing $c_s = c^*$ turns $K_s$ into unblocked variables (strictly decreasing the number of blocked variables from $r$ to $\le r - 1$) and partitions the remaining domains into pairwise disjoint slices summing to $\le N$. Because $\sum_{s, c^*} N_{s, c^*}^2 \le (\sum_{s, c^*} N_{s, c^*})^2 \le N^2$, the polynomial exponent stays $N^2$ at every recursion depth, yielding total time $2^{O(k^3)} N^2$.

---

## 4. Part I: Preprocessing, Anchoring, and Mirsky Chain Decomposition

### 4.1 Preprocessing and Exact Type Classification (Step 0)

1. **Trivial and $0$-edge paths:** If $k = 0$, return $\emptyset$. Any path $P \in \mathcal{P}$ consisting of a single grid vertex ($0$ grid edges) shares no grid edge with any path (including another $0$-edge path at the same vertex). Collect all $0$-edge paths into $Z \subseteq \mathcal{P}$. If $|Z| \ge k$, return any $k$ elements of $Z$. Otherwise replace $k \leftarrow k - |Z|$ and $\mathcal{P} \leftarrow \mathcal{P} \setminus Z$. If $|\mathcal{P}| < k$, return `NO`; if $k = 1$, return $Z \cup \{P\}$ for any $P \in \mathcal{P}$. Thus henceforth **$k \ge 2$** and every $P \in \mathcal{P}$ has edge set $E(P) \neq \emptyset$.
2. **Coordinate compression:** Let $X \subset \mathbb{Z}$ (resp. $Y \subset \mathbb{Z}$) be the set of all distinct $x$-coordinates (resp. $y$-coordinates) of endpoints and bends of paths in $\mathcal{P}$; clearly $|X|, |Y| \le 2n$. Replace every coordinate by its $1$-based rank in $X$ or $Y$ in $O(n \log n)$ comparisons. Two closed integer intervals $[a, b]$ and $[a', b']$ share at least one grid edge iff $\max(a, a') < \min(b, b')$, and two distinct points share a row/column iff their coordinates are equal; both predicates are preserved by any strictly increasing map on $X$ and $Y$. Henceforth all coordinates lie in $\{1, \dots, 2n\}$, so every integer occupies $O(\log n)$ bits.
3. **Six-type classification:** Partition every $P \in \mathcal{P}$ (each having at least one grid edge and at most one bend) into six exact types $\sigma(P) \in \{\mathrm{H}, \mathrm{V}, \mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\}$:
   - $\mathrm{H}$ (purely horizontal, $0$ bends): horizontal interval $[l(P), u(P)]$ on row $r(P)$ with $l(P) < u(P)$; no vertical edges.
   - $\mathrm{V}$ (purely vertical, $0$ bends): vertical interval $[d(P), t(P)]$ on column $c(P)$ with $d(P) < t(P)$; no horizontal edges.
   - $\mathrm{BL}$ ($\llcorner$): corner $(c(P), r(P))$, horizontal $[l(P), u(P)] = [c(P), u(P)]$ on row $r(P)$ ($c(P) < u(P)$), vertical $[d(P), t(P)] = [r(P), t(P)]$ on column $c(P)$ ($r(P) < t(P)$).
   - $\mathrm{TL}$ ($\ulcorner$): corner $(c(P), r(P))$, horizontal $[c(P), u(P)]$ ($c(P) < u(P)$), vertical $[d(P), r(P)]$ ($d(P) < r(P)$).
   - $\mathrm{BR}$ ($\lrcorner$): corner $(c(P), r(P))$, horizontal $[l(P), c(P)]$ ($l(P) < c(P)$), vertical $[r(P), t(P)]$ ($r(P) < t(P)$).
   - $\mathrm{TR}$ ($\urcorner$): corner $(c(P), r(P))$, horizontal $[l(P), c(P)]$ ($l(P) < c(P)$), vertical $[d(P), r(P)]$ ($d(P) < r(P)$).

   Call paths of type $\{\mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\}$ **bent**. Two paths $P, Q \in \mathcal{P}$ share a grid edge iff either:
   - $\sigma(P) \neq \mathrm{V}$, $\sigma(Q) \neq \mathrm{V}$, $r(P) = r(Q)$, and $\max(l(P), l(Q)) < \min(u(P), u(Q))$; or
   - $\sigma(P) \neq \mathrm{H}$, $\sigma(Q) \neq \mathrm{H}$, $c(P) = c(Q)$, and $\max(d(P), d(Q)) < \min(t(P), t(Q))$.
   In particular, because every $P \in \mathcal{P}$ has $E(P) \neq \emptyset$, any $k$ pairwise edge-disjoint paths in $\mathcal{P}$ are automatically pairwise distinct.

4. **Deduplication and containment pruning:** Sort $\mathcal{P}$ by non-decreasing $|E(P)|$ (breaking ties by original input index) and iterate through $\mathcal{P}$, discarding $P$ whenever some already-retained path $Q$ satisfies $E(Q) \subseteq E(P)$ (this takes $O(n^2)$ time). If an independent set $S$ of size $k$ contains a discarded $P$, then $Q \notin S$ (since $\emptyset \neq E(Q) \subseteq E(P)$) and $(S \setminus \{P\}) \cup \{Q\}$ is still an independent set of size $k$. Thus $\mathrm{OPT} \ge k$ is preserved, and henceforth no two distinct paths $P, Q \in \mathcal{P}$ satisfy $E(Q) \subseteq E(P)$. (If $|\mathcal{P}| < k$, return `NO`.)

   **Immediate consequences of containment-freeness:**
   - For distinct $P, Q \in \mathcal{P}$ of type $\mathrm{H}$ on the same row $r$: $l(P) \neq l(Q)$, $u(P) \neq u(Q)$, and $l(P) < l(Q) \iff u(P) < u(Q)$. Symmetrically for type $\mathrm{V}$ on the same column $c$: $d(P) < d(Q) \iff t(P) < t(Q)$.
   - For distinct bent $P, Q \in \mathcal{P}$ of the same type $\sigma$ and the same corner $(c, r)$: their horizontal arm lengths $u - l$ are strictly distinct, their vertical arm lengths $t - d$ are strictly distinct, and $u(P) - l(P) < u(Q) - l(Q) \iff t(P) - d(P) > t(Q) - d(Q)$.

### 4.2 Anchoring via a Greedy Maximal Independent Set (Step 1)

Compute greedily a maximal independent set $A \subseteq \mathcal{P}$ in $O(n^2)$ time. If $|A| \ge k$, return $Z$ together with any $k$ paths of $A$. Otherwise $|A| \le k - 1$. Define
$$R_A := \{r(Q) : Q \in A,\ \sigma(Q) \neq \mathrm{V}\}, \qquad C_A := \{c(Q) : Q \in A,\ \sigma(Q) \neq \mathrm{H}\},$$
so $|R_A| \le k - 1$ and $|C_A| \le k - 1$. Define the three sets:
$$\begin{aligned}
\mathcal{P}_{HV} &:= \{P \in \mathcal{P} : \sigma(P) \in \{\mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\},\ r(P) \in R_A,\ c(P) \in C_A\}, \\
\mathcal{P}_H &:= \{P \in \mathcal{P} \setminus \mathcal{P}_{HV} : \sigma(P) \neq \mathrm{V},\ r(P) \in R_A\}, \\
\mathcal{P}_V &:= \{P \in \mathcal{P} \setminus \mathcal{P}_{HV} : \sigma(P) \neq \mathrm{H},\ c(P) \in C_A\}.
\end{aligned}$$

**Lemma 1 (Anchoring Partition).** *The sets $\mathcal{P}_{HV}, \mathcal{P}_H, \mathcal{P}_V$ partition $\mathcal{P}$. Moreover:*
1. *Every bent $P \in \mathcal{P}_H$ has $r(P) \in R_A$ and $c(P) \notin C_A$; every bent $P \in \mathcal{P}_V$ has $c(P) \in C_A$ and $r(P) \notin R_A$.*
2. *No path in $\mathcal{P}_H$ shares a grid edge with any path in $\mathcal{P}_V$.*
3. *No path in $\mathcal{P}_{HV}$ shares a vertical grid edge with any path in $\mathcal{P}_H$, and no path in $\mathcal{P}_{HV}$ shares a horizontal grid edge with any path in $\mathcal{P}_V$.*

*Proof.* By maximality of $A$, every $P \in \mathcal{P}$ shares a grid edge with some $Q \in A$ (taking $Q = P$ if $P \in A$, as $E(P) \neq \emptyset$). If they share a horizontal edge, then $\sigma(P) \neq \mathrm{V}$ and $r(P) = r(Q) \in R_A$, so $P \in \mathcal{P}_{HV} \cup \mathcal{P}_H$. Otherwise they share a vertical edge, so $\sigma(P) \neq \mathrm{H}$ and $c(P) = c(Q) \in C_A$, giving $P \in \mathcal{P}_{HV} \cup \mathcal{P}_V$. If $P \in \mathcal{P}_H \cap \mathcal{P}_V$, then $\sigma(P) \notin \{\mathrm{H}, \mathrm{V}\}$, $r(P) \in R_A$, and $c(P) \in C_A$, so $P \in \mathcal{P}_{HV}$, contradicting the definitions. Claim (1) is immediate from subtracting $\mathcal{P}_{HV}$. For (2), let $P \in \mathcal{P}_H$ and $Q \in \mathcal{P}_V$; if they share a horizontal edge then $\sigma(Q) \neq \mathrm{V}$ and $r(Q) = r(P) \in R_A$, contradicting $Q \in \mathcal{P}_V$; if they share a vertical edge then $\sigma(P) \neq \mathrm{H}$ and $c(P) = c(Q) \in C_A$, contradicting $P \in \mathcal{P}_H$. Claim (3) follows identically from $c(P) \notin C_A$ for bent $P \in \mathcal{P}_H$ and $r(Q) \notin R_A$ for bent $Q \in \mathcal{P}_V$. $\square$

### 4.3 Pruning and Mirsky Chain Decomposition (Step 2)

For any independent set $S \subseteq \mathcal{P}$ of size $k$, define the potential
$$\Phi(S) := \sum_{P \in S \cap \mathcal{P}_H} \bigl(u(P) - l(P)\bigr) + \sum_{P \in S \cap \mathcal{P}_V} \bigl(t(P) - d(P)\bigr) \in \mathbb{Z}_{\ge 0}.$$
(Every term is well-defined because no $P \in \mathcal{P}_H$ has type $\mathrm{V}$ and no $P \in \mathcal{P}_V$ has type $\mathrm{H}$.) Whenever $\mathcal{P}$ admits at least one independent set of size $k$, fix a **$\Phi$-minimizing** independent set $S^* \subseteq \mathcal{P}$ of size $k$.

Partition $\mathcal{P}_{HV}, \mathcal{P}_H, \mathcal{P}_V$ into buckets:
- $D_{r, c, \sigma}^{HV} := \{P \in \mathcal{P}_{HV} : r(P) = r,\ c(P) = c,\ \sigma(P) = \sigma\}$ for $r \in R_A, c \in C_A, \sigma \in \{\mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\}$.
- $D_{r, \sigma}^{H} := \{P \in \mathcal{P}_H : r(P) = r,\ \sigma(P) = \sigma\}$ for $r \in R_A, \sigma \in \{\mathrm{H}, \mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\}$.
- $D_{c, \sigma}^{V} := \{P \in \mathcal{P}_V : c(P) = c,\ \sigma(P) = \sigma\}$ for $c \in C_A, \sigma \in \{\mathrm{V}, \mathrm{BL}, \mathrm{TL}, \mathrm{BR}, \mathrm{TR}\}$.

For each bent bucket of $\mathcal{P}_H$ and $\mathcal{P}_V$, define a **pruned** subset $\widehat{D} \subseteq D$:
- If $D = D_{r, \sigma}^H$ with $\sigma \in \{\mathrm{BL}, \mathrm{TL}\}$: for each column $c \in \{c(Q) : Q \in D\}$, let $u_{\min}(c) := \min\{u(Q) : Q \in D,\ c(Q) = c\}$. For $P \in D$, set $\mathrm{dom}(P) := \{c' : c' > c(P) \text{ and } u_{\min}(c') \le u(P)\}$ and $\widehat{D} := \{P \in D : |\mathrm{dom}(P)| \le k - 1\}$.
- If $D = D_{r, \sigma}^H$ with $\sigma \in \{\mathrm{BR}, \mathrm{TR}\}$: let $l_{\max}(c) := \max\{l(Q) : Q \in D,\ c(Q) = c\}$, $\mathrm{dom}(P) := \{c' : c' < c(P) \text{ and } l_{\max}(c') \ge l(P)\}$, and $\widehat{D} := \{P \in D : |\mathrm{dom}(P)| \le k - 1\}$.
- If $D = D_{c, \sigma}^V$ with $\sigma \in \{\mathrm{BL}, \mathrm{BR}\}$: let $t_{\min}(r) := \min\{t(Q) : Q \in D,\ r(Q) = r\}$, $\mathrm{dom}(P) := \{r' : r' > r(P) \text{ and } t_{\min}(r') \le t(P)\}$, and $\widehat{D} := \{P \in D : |\mathrm{dom}(P)| \le k - 1\}$.
- If $D = D_{c, \sigma}^V$ with $\sigma \in \{\mathrm{TL}, \mathrm{TR}\}$: let $d_{\max}(r) := \max\{d(Q) : Q \in D,\ r(Q) = r\}$, $\mathrm{dom}(P) := \{r' : r' < r(P) \text{ and } d_{\max}(r') \ge d(P)\}$, and $\widehat{D} := \{P \in D : |\mathrm{dom}(P)| \le k - 1\}$.

**Lemma 2 (Optimality-Preserving Pruning).** *If $S^*$ is a $\Phi$-minimizing independent set of size $k$, then for every bent bucket $D$ of $\mathcal{P}_H$ or $\mathcal{P}_V$, we have $S^* \cap D \subseteq \widehat{D}$.*

*Proof.* We give the proof for $D = D_{r, \sigma}^H$ with $\sigma \in \{\mathrm{BL}, \mathrm{TL}\}$; the other three cases are completely symmetric (reflecting horizontally and/or swapping horizontal and vertical axes). Suppose for contradiction that $P \in S^* \cap D$ satisfies $|\mathrm{dom}(P)| \ge k$. Let
$$F := \{c(Q) : Q \in S^* \setminus \{P\},\ \sigma(Q) \neq \mathrm{H}\}.$$
Since $|F| \le |S^* \setminus \{P\}| = k - 1 < |\mathrm{dom}(P)|$, there exists $c' \in \mathrm{dom}(P) \setminus F$. Pick $P' \in D$ with $c(P') = c'$ and $u(P') = u_{\min}(c')$. By definition of $\mathrm{dom}(P)$, we have $c' > c(P)$ and $u(P') \le u(P)$. Since $\sigma(P') \neq \mathrm{H}$ and $c(P') = c' \notin F \cup \{c(P)\}$, we have $P' \notin S^*$. Set $S' := (S^* \setminus \{P\}) \cup \{P'\}$, so $|S'| = k$.

Take any $Q \in S^* \setminus \{P\}$:
- *Horizontally:* $r(P') = r = r(P)$ and $[l(P'), u(P')] = [c', u(P')] \subsetneq [c(P), u(P)] = [l(P), u(P)]$. Since $P$ and $Q$ share no horizontal grid edge, neither do $P'$ and $Q$.
- *Vertically:* If $\sigma(Q) = \mathrm{H}$, $Q$ has no vertical edges; otherwise $c(Q) \in F$, so $c(Q) \neq c' = c(P')$, and $P', Q$ share no vertical grid edge.

Thus $S'$ is an independent set of size $k$. Because both $P$ and $P'$ lie in $D \subseteq \mathcal{P}_H$,
$$\Phi(S') - \Phi(S^*) = \bigl(u(P') - c'\bigr) - \bigl(u(P) - c(P)\bigr) = \bigl(u(P') - u(P)\bigr) - \bigl(c' - c(P)\bigr) < 0,$$
contradicting the $\Phi$-minimality of $S^*$. (Note that $c' \notin C_A$ holds automatically because $P' \in D \subseteq \mathcal{P}_H$.) $\square$

Next, we decompose each pruned bent bucket $\widehat{D}$ into at most $k$ **chains** using Mirsky's theorem:
- On $\widehat{D}_{r, \sigma}^H$ ($\sigma \in \{\mathrm{BL}, \mathrm{TL}\}$), define $P \prec P' \iff c(P) < c(P') \text{ and } u(P) \ge u(P')$; order each resulting antichain by increasing $(c(P), u(P))$.
- On $\widehat{D}_{r, \sigma}^H$ ($\sigma \in \{\mathrm{BR}, \mathrm{TR}\}$), define $P \prec P' \iff c(P) < c(P') \text{ and } l(P) \ge l(P')$; order each resulting antichain by increasing $(c(P), l(P))$.
- On $\widehat{D}_{c, \sigma}^V$ ($\sigma \in \{\mathrm{BL}, \mathrm{BR}\}$), define $P \prec P' \iff r(P) < r(P') \text{ and } t(P) \ge t(P')$; order each resulting antichain by increasing $(r(P), t(P))$.
- On $\widehat{D}_{c, \sigma}^V$ ($\sigma \in \{\mathrm{TL}, \mathrm{TR}\}$), define $P \prec P' \iff r(P) < r(P') \text{ and } d(P) \ge d(P')$; order each resulting antichain by increasing $(r(P), d(P))$.

For the remaining (unpruned) non-empty buckets, each forms a single ordered chain:
- $D_{r, c, \sigma}^{HV}$: ordered by strictly increasing horizontal arm length $u(P) - l(P)$.
- $D_{r, \mathrm{H}}^H$: ordered by strictly increasing $l(P)$.
- $D_{c, \mathrm{V}}^V$: ordered by strictly increasing $d(P)$.

**Lemma 3 (Mirsky Chain Decomposition).** *Let $\mathcal{C}$ be the collection of all non-empty ordered chains constructed above. Then:*
1. *$\mathcal{C}$ is computable in $O(n^2)$ time and covers all of $\mathcal{P}_{HV} \cup \bigcup_r D_{r, \mathrm{H}}^H \cup \bigcup_c D_{c, \mathrm{V}}^V$ and all pruned buckets $\widehat{D}$; in particular, $S^* \subseteq \bigcup_{C \in \mathcal{C}} C$.*
2. *$|\mathcal{C}| \le 4(k-1)^2 + 2(k-1)(4k+1) \le 12k^2$ (for all $k \ge 2$).*
3. *For every chain $C = (P_0, P_1, \dots, P_{m-1}) \in \mathcal{C}$, the lexicographic sort key is strictly distinct on $C$, and the endpoints obey the exact monotonicities in the table below ($\uparrow$ = strictly increasing, $\nearrow$ = non-decreasing, $\downarrow$ = strictly decreasing, $=$ = constant, and "in-block" denotes monotonicity restricted to each maximal contiguous block of equal $c(P_i)$ for $\mathcal{P}_H$ or equal $r(P_i)$ for $\mathcal{P}_V$):*

| Source | Type | $r$ | $c$ | $l$ | $u$ | $d$ | $t$ |
|---|---|---|---|---|---|---|---|
| $HV$ | $\mathrm{BL}$ | $=$ | $=$ | $=$ | $\uparrow$ | $=$ | $\downarrow$ |
| $HV$ | $\mathrm{TL}$ | $=$ | $=$ | $=$ | $\uparrow$ | $\uparrow$ | $=$ |
| $HV$ | $\mathrm{BR}$ | $=$ | $=$ | $\downarrow$ | $=$ | $=$ | $\downarrow$ |
| $HV$ | $\mathrm{TR}$ | $=$ | $=$ | $\downarrow$ | $=$ | $\uparrow$ | $=$ |
| $H$ | $\mathrm{H}$ | $=$ | — | $\uparrow$ | $\uparrow$ | — | — |
| $H$ | $\mathrm{BL}$ | $=$ | $\nearrow$ | $\nearrow$ | $\uparrow$ | $=$ | $\downarrow$ in-block |
| $H$ | $\mathrm{TL}$ | $=$ | $\nearrow$ | $\nearrow$ | $\uparrow$ | $\uparrow$ in-block | $=$ |
| $H$ | $\mathrm{BR}$ | $=$ | $\nearrow$ | $\uparrow$ | $\nearrow$ | $=$ | $\uparrow$ in-block |
| $H$ | $\mathrm{TR}$ | $=$ | $\nearrow$ | $\uparrow$ | $\nearrow$ | $\downarrow$ in-block | $=$ |
| $V$ | $\mathrm{V}$ | — | $=$ | — | — | $\uparrow$ | $\uparrow$ |
| $V$ | $\mathrm{BL}$ | $\nearrow$ | $=$ | $=$ | $\downarrow$ in-block | $\nearrow$ | $\uparrow$ |
| $V$ | $\mathrm{BR}$ | $\nearrow$ | $=$ | $\uparrow$ in-block | $=$ | $\nearrow$ | $\uparrow$ |
| $V$ | $\mathrm{TL}$ | $\nearrow$ | $=$ | $=$ | $\uparrow$ in-block | $\uparrow$ | $\nearrow$ |
| $V$ | $\mathrm{TR}$ | $\nearrow$ | $=$ | $\downarrow$ in-block | $=$ | $\uparrow$ | $\nearrow$ |

*Proof.* Each relation $\prec$ is irreflexive (first coordinate uses $<$) and transitive ($<$ and $\ge$ are transitive), hence a strict partial order. Consider a chain $P^{(1)} \prec \dots \prec P^{(s)}$ in $\widehat{D}_{r, \sigma}^H$:
- For $\sigma \in \{\mathrm{BL}, \mathrm{TL}\}$: for every $j \in \{2, \dots, s\}$, $c(P^{(j)}) > c(P^{(1)})$ and $u_{\min}(c(P^{(j)})) \le u(P^{(j)}) \le u(P^{(1)})$, so $c(P^{(j)}) \in \mathrm{dom}(P^{(1)})$. Since $c(P^{(2)}) < \dots < c(P^{(s)})$ are pairwise distinct, $s - 1 \le |\mathrm{dom}(P^{(1)})| \le k - 1$, giving $s \le k$.
- For $\sigma \in \{\mathrm{BR}, \mathrm{TR}\}$: for every $j \in \{1, \dots, s - 1\}$, $c(P^{(j)}) < c(P^{(s)})$ and $l_{\max}(c(P^{(j)})) \ge l(P^{(j)}) \ge l(P^{(s)})$, so $c(P^{(j)}) \in \mathrm{dom}(P^{(s)})$, again giving $s \le k$.
- The two $\mathcal{P}_V$ cases are identical with $(r, t)$ and $(r, d)$.

By Mirsky's theorem, assigning each $P \in \widehat{D}$ its height $h(P) := 1 + \max(\{0\} \cup \{h(Q) : Q \in \widehat{D},\ Q \prec P\}) \in \{1, \dots, k\}$ partitions $\widehat{D}$ into at most $k$ antichains $M_1, \dots, M_k$. Computing $u_{\min}$/$l_{\max}$, $\mathrm{dom}(P)$, and $h(P)$ (via DP in lexicographic order of the first coordinate, as $Q \prec P$ implies strict inequality on the first coordinate) takes $O(|D|^2)$ time per bucket; since buckets are pairwise disjoint, total time is $O(n^2)$.

For (2), $|R_A| \le k - 1$ and $|C_A| \le k - 1$, yielding at most $4(k-1)^2$ chains from $\mathcal{P}_{HV}$, at most $(k-1)(1 + 4k)$ from $\mathcal{P}_H$, and at most $(k-1)(1 + 4k)$ from $\mathcal{P}_V$. Summing gives $4(k^2 - 2k + 1) + 2(4k^2 - 3k - 1) = 12k^2 - 14k + 2 \le 12k^2$.

For (3), in any antichain of $\widehat{D}_{r, \sigma}^H$ with $\sigma \in \{\mathrm{BL}, \mathrm{TL}\}$, two distinct elements with $c(P) = c(P')$ share a corner and type, so by containment-freeness $u(P) \neq u(P')$, making $(c, u)$ strictly distinct. For $i < j$: if $c(P_i) = c(P_j)$ then $u(P_i) < u(P_j)$, so the horizontal arm strictly grows and the vertical arm strictly shrinks ($t$ strictly decreases for $\mathrm{BL}$, $d$ strictly increases for $\mathrm{TL}$); if $c(P_i) < c(P_j)$ then $P_i \not\prec P_j$ forces $u(P_i) < u(P_j)$. For $\sigma \in \{\mathrm{BR}, \mathrm{TR}\}$ sorted by $(c, l)$: if $c(P_i) = c(P_j)$ then $l(P_i) < l(P_j)$, so the horizontal arm $c - l$ strictly shrinks and the vertical arm strictly grows ($t$ strictly increases for $\mathrm{BR}$, $d$ strictly decreases for $\mathrm{TR}$); if $c(P_i) < c(P_j)$ then $P_i \not\prec P_j$ forces $l(P_i) < l(P_j)$. The $HV$, $\mathrm{H}$, $\mathrm{V}$, and $V$-bent rows follow directly from containment-freeness and axis symmetry. $\square$

---

## 5. Part II: Exact Reduction to `Block2SAT-CSP`

**Notation.** For an integer $m \ge 1$, write $[m]_0 := \{0, 1, \dots, m - 1\}$. Call an integer array $f : [m]_0 \to \mathbb{Z}$ **monotone** if it is either non-decreasing ($f(0) \le \dots \le f(m-1)$) or non-increasing ($f(0) \ge \dots \ge f(m-1)$); assign $\mathrm{sgn}(f) = +1$ in the former case and $\mathrm{sgn}(f) = -1$ in the latter (choosing $+1$ when $f$ is constant). A **monotone constraint** on $(x_i, x_j) \in [m_i]_0 \times [m_j]_0$ is a quadruple $(i, f, j, g)$ where $f : [m_i]_0 \to \mathbb{Z}$ and $g : [m_j]_0 \to \mathbb{Z}$ are monotone, asserting $f(x_i) \le g(x_j)$. (Notice this single syntax captures all four sign combinations: monotone $f_1(x_i) \le f_2(x_j)$, reverse monotone, and anti-monotone $f_1(x_i) + f_2(x_j) \le C$ via $f_1(x_i) \le C - f_2(x_j)$ and $f_1(x_i) + f_2(x_j) \ge C$ via $-f_1(x_i) \le f_2(x_j) - C$.)

**Definition 1 (`Block2SAT-CSP`).** An instance $\mathcal{I} = (k, (m_i), (K_a, L_a, (b_i)), \Phi, \Psi, U)$ consists of:
- $k \ge 1$ variables $x_0, \dots, x_{k-1}$ with domains $[m_i]_0$ ($m_i \ge 1$; if any $m_i = 0$ the instance is trivially unsatisfiable); let $N := \sum_{i=0}^{k-1} m_i$ be the total domain size.
- $q \ge 0$ pairwise disjoint non-empty subsets (**components**) $K_0, \dots, K_{q-1} \subseteq [k]_0$. Variables in $R := \bigcup_{a=0}^{q-1} K_a$ are **blocked** (write $r := |R|$); variables in $[k]_0 \setminus R$ are **unblocked**.
- For each $a \in [q]_0$, an integer $L_a \ge 1$ and, for each $i \in K_a$, a **non-decreasing surjective** map $b_i : [m_i]_0 \to [L_a]_0$. Thus for each block $c \in [L_a]_0$, the preimage $B_i(c) := b_i^{-1}(c)$ is a non-empty contiguous interval of $[m_i]_0$; write $\mathrm{off}_i(x) \in [|B_i(b_i(x))|]_0$ for the local $0$-based offset of $x$ inside $B_i(b_i(x))$.
- **Intra-block constraints $\Phi$:** for each $a \in [q]_0$ and $c \in [L_a]_0$, a unary mask $U^{(a, c)}_i \subseteq [|B_i(c)|]_0$ for each $i \in K_a$ and a set $\Phi^{(a, c)}$ of monotone constraints on pairs $(i, j) \in K_a^2$ ($i < j$) over the local domains $[|B_i(c)|]_0 \times [|B_j(c)|]_0$, with at most $4$ constraints per unordered pair $\{i, j\}$ (hence $|\Phi^{(a, c)}| \le 4\binom{|K_a|}{2} \le 2|K_a|^2$).
- **Global constraints $(\Psi, U)$:** a unary mask $U_i \subseteq [m_i]_0$ for each $i \in [k]_0$ and a list $\Psi$ of monotone constraints $(i, f, j, g)$ on $[m_i]_0 \times [m_j]_0$ (possibly $i = j$).

A tuple $(x_0, \dots, x_{k-1}) \in \prod_i [m_i]_0$ **satisfies** $\mathcal{I}$ iff: (i) $x_i \in U_i$ for all $i$; (ii) $f(x_i) \le g(x_j)$ for all $(i, f, j, g) \in \Psi$; (iii) for every $a \in [q]_0$, all $i \in K_a$ share the same block $b_i(x_i) =: c_a \in [L_a]_0$; and (iv) for every $a \in [q]_0$ with $c = c_a$, $\mathrm{off}_i(x_i) \in U^{(a, c)}_i$ for all $i \in K_a$ and $f(\mathrm{off}_i(x_i)) \le g(\mathrm{off}_j(x_j))$ for all $(i, f, j, g) \in \Phi^{(a, c)}$.

*(Remark on non-majority intra-block pairs:* When a $\mathrm{BL}$ chain and a $\mathrm{TL}$ chain in $\mathcal{P}_H$ share an unknown column $c$ on rows $r_i < r_j$, vertical disjointness requires $t(x_i) \le d(x_j)$, where $t$ is strictly decreasing in-block and $d$ is strictly increasing in-block. Even on $L = 2$ blocks $\{0\}$ and $\{1, 2\}$, this produces $R = \{(0,0), (1,2), (2,1), (2,2)\}$, which is **not** closed under componentwise majority ($\mathrm{maj}((0,0),(1,2),(2,1)) = (1,1) \notin R$) and hence cannot be expressed by a single order-encoded 2-SAT formula—which is precisely why `Block2SAT-CSP` isolates $\Phi^{(a, c)}$ inside equal-block components.)

### 5.1 Constructing the `Block2SAT-CSP` Instances (Steps 3–4)

Iterate over all $k$-element multisets of chains $(C_0, \dots, C_{k-1})$ drawn from $\mathcal{C}$ (with repetition allowed, since $S^*$ may contain multiple paths from the same chain). For each $i \in [k]_0$, denote the source $\mathrm{src}(i) \in \{HV, H, V\}$, type $\sigma_i$, and chain entries $P_{i, 0}, \dots, P_{i, m_i - 1}$.

Let $H_{\mathrm{bent}} := \{i : \mathrm{src}(i) = H,\ \sigma_i \neq \mathrm{H}\}$ and $V_{\mathrm{bent}} := \{i : \mathrm{src}(i) = V,\ \sigma_i \neq \mathrm{V}\}$. For each row $r \in R_A$, let $G_r := \{i : \mathrm{src}(i) \in \{HV, H\},\ r_i = r\}$; for each column $c \in C_A$, let $H_c := \{i : \mathrm{src}(i) \in \{HV, V\},\ c_i = c\}$.

Branch over:
1. An ordered partition $(E_1, \dots, E_p)$ of $H_{\mathrm{bent}}$ (meaning $c(P_i) = c(P_j)$ for $i, j$ in the same class, and $c(P_i) < c(P_j)$ for $i \in E_s, j \in E_{s+1}$).
2. An ordered partition $(E'_1, \dots, E'_{p'})$ of $V_{\mathrm{bent}}$ (same for rows $r(P_i)$).
3. For each $r \in R_A$, a linear ordering $\pi_r$ of $G_r$ (left-to-right order of horizontal arms on row $r$).
4. For each $c \in C_A$, a linear ordering $\pi'_c$ of $H_c$ (bottom-to-top order of vertical arms on column $c$).

For each branch, build a `Block2SAT-CSP` instance $\mathcal{I}$ as follows:
- **Same-corner compatibility filter:** Inside each class $E_s$, group indices by their fixed row $r_i$. If any row has $\ge 3$ indices, or $2$ indices with $\{\sigma_i, \sigma_j\} \notin \{\{\mathrm{BL}, \mathrm{TR}\}, \{\mathrm{TL}, \mathrm{BR}\}\}$, prune the branch. Do the symmetric check for each $E'_s$ (grouping by fixed column $c_i$).
- **Common-coordinate restriction & components:** For each class $E_s$ with $|E_s| \ge 2$, let $W_s := \bigcap_{i \in E_s} \{c(P_{i, x}) : x \in [m_i]_0\}$. If $W_s = \emptyset$, prune. Otherwise restrict each $C_i$ ($i \in E_s$) to entries with $c(P_{i, x}) \in W_s$ (preserving order; re-index to $[m'_i]_0$). Create a component $K_a = E_s$ with $L_a = |W_s|$ and $b_i(x)$ equal to the $0$-based rank of $c(P_{i, x})$ in $W_s$ (non-decreasing by Lemma 3, surjective by definition of $W_s$). Do the symmetric construction for each $E'_s$ with $|E'_s| \ge 2$ using rows. Singleton classes, $\mathrm{H}/\mathrm{V}$ chains, and $HV$ chains remain unblocked.
- **Intra-block constraints $\Phi$:** For each $H$-component $K_a = E_s$, each block $c \in [L_a]_0$ (corresponding to column $w \in W_s$), and each pair $\{i, j\} \subseteq E_s$ ($i \neq j$):
  - If $r_i = r_j$: by the filter above, $\{\sigma_i, \sigma_j\} \in \{\{\mathrm{BL}, \mathrm{TR}\}, \{\mathrm{TL}, \mathrm{BR}\}\}$, so paths with corner $(w, r_i)$ only meet at the grid vertex $(w, r_i)$ and share no grid edge; add no constraint.
  - Otherwise assume $r_i < r_j$:
    - $\sigma_i \in \{\mathrm{TL}, \mathrm{TR}\}$ and $\sigma_j \in \{\mathrm{BL}, \mathrm{BR}\}$: $[d_i, r_i]$ and $[r_j, t_j]$ are always edge-disjoint; add no constraint.
    - $\sigma_i, \sigma_j \in \{\mathrm{BL}, \mathrm{BR}\}$: edge-disjoint iff $t_i(x_i) \le r_j$; encode as unary mask on $B_i(c)$.
    - $\sigma_i, \sigma_j \in \{\mathrm{TL}, \mathrm{TR}\}$: edge-disjoint iff $r_i \le d_j(x_j)$; encode as unary mask on $B_j(c)$.
    - $\sigma_i \in \{\mathrm{BL}, \mathrm{BR}\}$ and $\sigma_j \in \{\mathrm{TL}, \mathrm{TR}\}$: edge-disjoint iff $t_i(x_i) \le d_j(x_j)$ (since $r_i < t_i$, $r_i < r_j$, and $d_j < r_j$); by Lemma 3 both $t_i$ and $d_j$ are strictly monotone on $B_i(c)$ and $B_j(c)$, so add the monotone constraint $(i, t_i|_{B_i(c)}, j, d_j|_{B_j(c)})$.

  For each $V$-component $K_a = E'_s$, each block $r \in [L_a]_0$, and each pair $\{i, j\} \subseteq E'_s$ with $c_i < c_j$, add the symmetric constraints: none for $\{\mathrm{BR}, \mathrm{TR}\}$ vs $\{\mathrm{BL}, \mathrm{TL}\}$; unary $u_i \le c_j$ for both in $\{\mathrm{BL}, \mathrm{TL}\}$; unary $c_i \le l_j$ for both in $\{\mathrm{BR}, \mathrm{TR}\}$; and monotone $u_i(x_i) \le l_j(x_j)$ for $\sigma_i \in \{\mathrm{BL}, \mathrm{TL}\}$ and $\sigma_j \in \{\mathrm{BR}, \mathrm{TR}\}$. (Note at most one binary constraint is added per unordered pair $\{i, j\}$, satisfying $|\Phi^{(a, c)}| \le \binom{|K_a|}{2} \le 4\binom{|K_a|}{2}$.)
- **Global constraints $\Psi$:**
  - For each $s \in \{1, \dots, p - 1\}$, pick $i \in E_s, j \in E_{s+1}$ and add $c_i(x_i) + 1 \le c_j(x_j)$ (both non-decreasing).
  - For each $s \in \{1, \dots, p' - 1\}$, pick $i \in E'_s, j \in E'_{s+1}$ and add $r_i(x_i) + 1 \le r_j(x_j)$ (both non-decreasing).
  - For each $r \in R_A$ and each consecutive pair $(i, j)$ in $\pi_r$, add $u_i(x_i) \le l_j(x_j)$ (both monotone by Lemma 3).
  - For each $c \in C_A$ and each consecutive pair $(i, j)$ in $\pi'_c$, add $t_i(x_i) \le d_j(x_j)$ (both monotone by Lemma 3).

**Lemma 4 (Reduction Correctness and Branch Count).** *The algorithm constructs at most $(48k^6)^k = 2^{O(k \log k)}$ valid `Block2SAT-CSP` instances $\mathcal{I}$, each with $k$ variables, $q \le \lfloor k/2 \rfloor$, total domain size $N \le kn$, and $|\Psi| \le 3k$. There exists a size-$k$ independent set in $\mathcal{P}$ iff at least one generated instance $\mathcal{I}$ is satisfiable; moreover, any satisfying assignment directly yields $k$ distinct pairwise edge-disjoint paths in $\mathcal{P}$.*

*Proof.* **Count & sizes:** If $T = |\mathcal{C}| = 0$, no $k$-multiset exists and we return `NO` immediately. Otherwise $1 \le T \le 12k^2$ and $k \ge 2$, so the number of $k$-multisets is $\binom{T + k - 1}{k} = \prod_{j=0}^{k-1} \frac{T + j}{j + 1} \le T^k \le (12k^2)^k$. The number of ordered partitions of a set of size $s \le k$ is $1$ if $s = 0$ and at most $s! \cdot 2^{s-1} \le (2s)^s \le (2k)^k$ if $s \ge 1$, so $(H_{\mathrm{bent}}, V_{\mathrm{bent}})$ give at most $(2k)^{2k}$ pairs. Since $\{G_r\}$ partition a subset of $[k]_0$, $\prod_r |G_r|! \le k! \le k^k$, and likewise $\prod_c |H_c|! \le k^k$. Multiplying gives $(12k^2 \cdot 4k^2 \cdot k^2)^k = (48k^6)^k$. Each $C_i$ has $m_i \le n$, so $N \le kn$; every component has size $\ge 2$, so $q \le \lfloor k/2 \rfloor$. Moreover, $\max(0, p - 1) + \max(0, p' - 1) \le |H_{\mathrm{bent}}| + |V_{\mathrm{bent}}| \le k$, $\sum_r \max(0, |G_r| - 1) \le k$, and $\sum_c \max(0, |H_c| - 1) \le k$, giving $|\Psi| \le 3k$ (in particular $|\Psi| \le 10k^2$, the invariant of Theorem 2).

**Soundness:** Suppose $(x_0, \dots, x_{k-1})$ satisfies $\mathcal{I}$ and yields paths $Q_0, \dots, Q_{k-1} \in \mathcal{P}$. Take any $i \neq j$.
- *Horizontal edges:* If $\sigma_i = \mathrm{V}$ or $\sigma_j = \mathrm{V}$, neither shares a horizontal edge. If $\mathrm{src}(i), \mathrm{src}(j) \in \{HV, H\}$ and $r_i = r_j = r$, then $i, j \in G_r$; assuming $i$ precedes $j$ in $\pi_r$, since $l(Q_t) < u(Q_t)$ for every $t \in G_r$, transitivity of the consecutive constraints in $\pi_r$ gives $u(Q_i) \le l(Q_j)$, so $Q_i, Q_j$ share no horizontal edge. If one is in $\{HV, H\}$ and the other in $V$, they share no edge by Lemma 1(2–3). If both are in $V$ (hence in $V_{\mathrm{bent}}$): if they lie in different classes $E'_s, E'_{s'}$ ($s < s'$), transitivity of the strict constraints (plus $r$-equality inside each class) gives $r(Q_i) < r(Q_j)$; if they lie in the same class $E'_s$, then $|E'_s| \ge 2$, $r(Q_i) = r(Q_j) = r^*$ by component equality, and the intra-block constraints (and same-corner filter when $c_i = c_j$) guarantee $Q_i, Q_j$ share no horizontal edge.
- *Vertical edges:* Completely symmetric.
Since every $Q_i$ has $E(Q_i) \neq \emptyset$, pairwise edge-disjointness implies $Q_0, \dots, Q_{k-1}$ are $k$ distinct paths forming an independent set.

**Completeness:** Suppose $\mathcal{P}$ has an independent set of size $k$, and let $S^*$ be $\Phi$-minimizing. By Lemmas 2–3, each of the $k$ paths of $S^*$ lies in some chain of $\mathcal{C}$, defining a $k$-multiset $(C_0, \dots, C_{k-1})$ and indices $x_i^*$ with $S^* = \{P_{0, x_0^*}, \dots, P_{k-1, x_{k-1}^*}\}$. Grouping $H_{\mathrm{bent}}$ by increasing $c(P_{i, x_i^*})$ and $V_{\mathrm{bent}}$ by increasing $r(P_{i, x_i^*})$ gives ordered partitions $(E_s), (E'_s)$. For any fixed row $r$ inside one $E_s$, at most two paths sharing the same grid corner $(w, r)$ can be pairwise edge-disjoint (there are only $4$ grid edges incident to $(w, r)$ and each bent path uses $2$), and the only edge-disjoint bent pairs at $(w, r)$ are $\{\mathrm{BL}, \mathrm{TR}\}$ and $\{\mathrm{TL}, \mathrm{BR}\}$; thus the branch is not pruned, and $w \in W_s$. For each $r \in R_A$, the positive-length horizontal intervals $\{[l(P_{i, x_i^*}), u(P_{i, x_i^*})] : i \in G_r\}$ are pairwise edge-disjoint, hence linearly ordered left-to-right by some $\pi_r$ with $u_i \le l_j$ for consecutive entries; symmetrically for each $\pi'_c$. Finally, every intra-block and global constraint of the resulting $\mathcal{I}$ holds at $(x_0^*, \dots, x_{k-1}^*)$. $\square$

---

## 6. Part III: Solving `Block2SAT-CSP` in $2^{O(k^3)} N^2$ Time

### 6.1 Order Encoding and Intra-Block Compression

For a variable $x_i \in [m_i]_0$, introduce Boolean variables $y_{i, t}$ for $1 \le t \le m_i - 1$ (representing $[x_i \ge t]$), together with constant sentinels $y_{i, t} := \mathrm{true}$ for $t \le 0$ and $y_{i, t} := \mathrm{false}$ for $t \ge m_i$, and the **chain clauses** $(\neg y_{i, t+1} \lor y_{i, t})$ for $1 \le t \le m_i - 2$. Valid Boolean assignments correspond bijectively to $x_i \in [m_i]_0$ via $x_i = \max\{t \in [m_i]_0 : y_{i, t} = \mathrm{true}\}$.

**Lemma 5 (Order Encoding & Constraint Compression).**
1. *For any monotone constraint $(i, f, j, g)$ on $[m_i]_0 \times [m_j]_0$ (allowing $i = j$), there is an equivalent conjunction of at most $m_i$ clauses of size $\le 2$ over the order-encoding variables of $x_i$ and $x_j$ (or an immediate contradiction if unsatisfiable), computable in $O(m_i \log m_j)$ time.*
2. *For any unary mask $U_i \subseteq [m_i]_0$, the condition $x_i \in U_i$ is equivalent to $\bigwedge_{t \in [m_i]_0 \setminus U_i} (\neg y_{i, t} \lor y_{i, t+1})$ (at most $m_i$ clauses, computable in $O(m_i)$ time).*
3. *Given $M$ monotone constraints on $[m_i]_0 \times [m_j]_0$ ($i < j$), their conjunction is equivalent to at most $4$ monotone constraints (one per sign pattern in $\{+1, -1\}^2$) of the form $h_1(x_i) \le x_j$, $x_j \le h_2(x_i)$, $x_j \le h_3(x_i)$, $h_4(x_i) \le x_j$, with $h_1, h_2$ non-decreasing and $h_3, h_4$ non-increasing (taking values in $\{-1, \dots, m_j\}$), computable in $O(M m_i \log m_j)$ time.*

*Proof.*
(1) For each $t \in [m_i]_0$, set $\lambda_i(t) := \neg y_{i, t}$ if $\mathrm{sgn}(f) = +1$ (meaning $\neg[x_i \ge t]$), and $\lambda_i(t) := y_{i, t+1}$ if $\mathrm{sgn}(f) = -1$ (meaning $\neg[x_i \le t]$). For the threshold $v = f(t)$, if $\mathrm{sgn}(g) = +1$, let $s = \min(\{m_j\} \cup \{y \in [m_j]_0 : g(y) \ge v\})$ and set $\mu_j(v) := y_{j, s}$ (meaning $g(x_j) \ge v$); if $\mathrm{sgn}(g) = -1$, let $s = \min(\{m_j\} \cup \{y \in [m_j]_0 : g(y) < v\})$ and set $\mu_j(v) := \neg y_{j, s}$ (meaning $x_j \le s - 1 \iff g(x_j) \ge v$). Emit $(\lambda_i(t) \lor \mu_j(f(t)))$, simplifying constants (`true` drops the clause; `false ∨ false` reports contradiction; `false ∨ ℓ` emits unit clause `(ℓ ∨ ℓ)`). If $f(x_i) \le g(x_j)$, then every $t$ with $\lambda_i(t) = \mathrm{false}$ satisfies $f(t) \le f(x_i) \le g(x_j)$ (by monotonicity of $f$), so $\mu_j(f(t)) = \mathrm{true}$. Conversely, if $f(x_i) > g(x_j)$, taking $t = x_i$ gives $\lambda_i(x_i) = \mathrm{false}$ and $\mu_j(f(x_i)) = \mathrm{false}$. (Nothing requires $i \neq j$.)

(2) Under the chain clauses, $\neg y_{i, t} \lor y_{i, t+1}$ holds iff $(x_i \ge t \implies x_i \ge t + 1) \iff x_i \neq t$. (When $m_i = 1$ and $0 \notin U_i$, this is $\mathrm{false} \lor \mathrm{false}$, an immediate contradiction.)

(3) Convert each $(i, f, j, g)$ using binary search on $g$: if $\mathrm{sgn}(g) = +1$, $f(x) \le g(y) \iff h(x) \le y$ where $h(x) = \min(\{m_j\} \cup \{y : g(y) \ge f(x)\})$ has $\mathrm{sgn}(h) = \mathrm{sgn}(f)$; if $\mathrm{sgn}(g) = -1$, $f(x) \le g(y) \iff y \le h(x)$ where $h(x) = \max(\{-1\} \cup \{y : g(y) \ge f(x)\})$ has $\mathrm{sgn}(h) = -\mathrm{sgn}(f)$. Taking the pointwise maximum of all $h_1$'s ($\mathrm{sgn} = +1$, lower bound on $y$) and of all $h_4$'s ($\mathrm{sgn} = -1$, lower bound), and the pointwise minimum of all $h_2$'s ($\mathrm{sgn} = +1$, upper bound) and of all $h_3$'s ($\mathrm{sgn} = -1$, upper bound), preserves monotonicity and combines all constraints of each pattern into one (initializing lower bounds to $0$ and upper bounds to $m_j - 1$; any constraint $(j, f, i, g)$ with $j > i$ is first rewritten as $(i, -g, j, -f)$). $\square$

### 6.2 Step A: 2-SAT Projection and Elimination of Unblocked Variables

**Lemma 6 (Step A).** *Given a `Block2SAT-CSP` instance $\mathcal{I}$ with $k$ variables, $r$ blocked variables in $q$ components, total domain size $N = \sum_i m_i$, and $|\Psi| \le 10k^2$, we can in $O(k^2 N^2)$ time either decide that $\mathcal{I}$ is unsatisfiable (or, when $q = 0$, return a satisfying assignment), or construct an equivalent `Block2SAT-CSP` instance $\mathcal{I}'$ having:*
- *$r' = r$ variables, all blocked (no unblocked variables), still in $q$ components, with total domain size $N' \le N$;*
- *no global unary masks ($U'_i = [m'_i]_0$) and at most $4\binom{r}{2} \le 2r^2$ global monotone constraints $\Psi'$, all strictly between **distinct** components;*
- *compressed intra-block constraints ($|\Phi'^{(a, c)}| \le 2|K_a|^2$);*
- *and a map reconstructing a satisfying assignment of $\mathcal{I}$ from any satisfying assignment of $\mathcal{I}'$ in $O(k^2 N)$ time.*

*Proof.* Build the 2-CNF formula $\mathcal{F}$ over the $V_{\mathrm{sat}} = \sum_{i=0}^{k-1} (m_i - 1) \le N$ order-encoding variables from: (a) all chain clauses, (b) all global unary masks $U_i$, (c) all global constraints $\Psi$, and (d) for every component $K_a$ ($a \in [q]_0$) and $v \in K_a$, the block-equality constraints $b_{v_0}(x_{v_0}) \le b_v(x_v)$ and $b_v(x_v) \le b_{v_0}(x_{v_0})$ (for the first element $v_0 \in K_a$). By Lemma 5, $\mathcal{F}$ has at most $N + N + 10k^2 N + 2N = O(k^2 N)$ clauses (if any encoding produces an immediate contradiction, return unsatisfiable). Note that $\mathcal{F}$ holds on an assignment iff conditions (i), (ii), and (iii) of Definition 1 hold.

Construct the standard implication digraph $G_{\mathrm{imp}}$ on the $2 V_{\mathrm{sat}} \le 2N$ literals: for each clause $(\ell_1 \lor \ell_2) \in \mathcal{F}$, add directed edges $\neg \ell_1 \to \ell_2$ and $\neg \ell_2 \to \ell_1$ (note a unit clause $(\ell \lor \ell)$ adds $\neg \ell \to \ell$). Write $u \leadsto v$ if $v$ is reachable from $u$ in $G_{\mathrm{imp}}$ (including $u \leadsto u$). By contrapositive symmetry, $u \leadsto v \iff \neg v \leadsto \neg u$. By the classical 2-SAT theorem, $\mathcal{F}$ is satisfiable iff no literal $\ell$ satisfies both $\ell \leadsto \neg \ell$ and $\neg \ell \leadsto \ell$. Run Tarjan's algorithm in $O(k^2 N)$ time: if unsatisfiable, return unsatisfiable; if $q = 0$, return the decoded assignment.

Otherwise compute full reachability from every literal by $2 V_{\mathrm{sat}}$ BFS runs in $O(N \cdot k^2 N) = O(k^2 N^2)$ time. Let $T_{\mathrm{forced}} := \{w : \neg w \leadsto w\}$; every satisfying assignment of $\mathcal{F}$ sets all $w \in T_{\mathrm{forced}}$ to $\mathrm{true}$, and $T_{\mathrm{forced}} \cap \neg T_{\mathrm{forced}} = \emptyset$. For each blocked variable $i \in R$, define its surviving domain $S_i \subseteq [m_i]_0$ as the set of $x \in [m_i]_0$ such that:
$$y_{i, x} \notin \neg T_{\mathrm{forced}}, \qquad y_{i, x+1} \notin T_{\mathrm{forced}}, \qquad \text{and (if } 1 \le x \le m_i - 2\text{) } y_{i, x} \not\leadsto y_{i, x+1}.$$
(Note $S_i$ need not be contiguous: an implication $y_{i, x} \leadsto y_{i, x+1}$ removes the single value $x$.) Clearly every solution of $\mathcal{F}$ has $x_i \in S_i$. If any $S_i = \emptyset$, return unsatisfiable. Write $S_i = \{s_i(0) < s_i(1) < \dots < s_i(\tilde{m}_i - 1)\}$ in increasing order.

For every pair $i < j$ in $R$ and every $p \in [\tilde{m}_i]_0$, compute four thresholds in $\{-1, \dots, \tilde{m}_j\}$ (treating constant sentinels as having no outgoing/incoming edges):
$$\begin{aligned}
f_1(p) &:= \max\bigl(\{0\} \cup \{q' \in [\tilde{m}_j]_0 : y_{i, s_i(p)} \leadsto y_{j, s_j(q')}\}\bigr), \\
f_3(p) &:= \min\bigl(\{\tilde{m}_j - 1\} \cup \{q' - 1 : q' \in [\tilde{m}_j]_0,\ y_{i, s_i(p)} \leadsto \neg y_{j, s_j(q')}\}\bigr), \\
f_4(p) &:= \max\bigl(\{0\} \cup \{q' \in [\tilde{m}_j]_0 : \neg y_{i, s_i(p) + 1} \leadsto y_{j, s_j(q')}\}\bigr), \\
f_2(p) &:= \min\bigl(\{\tilde{m}_j - 1\} \cup \{q' - 1 : q' \in [\tilde{m}_j]_0,\ \neg y_{i, s_i(p) + 1} \leadsto \neg y_{j, s_j(q')}\}\bigr).
\end{aligned}$$
By the chain edges $y_{i, t+1} \to y_{i, t}$ and $\neg y_{i, t} \to \neg y_{i, t+1}$, $f_1$ and $f_2$ are non-decreasing while $f_3$ and $f_4$ are non-increasing. (At the sentinel endpoints: if $s_i(0) = 0$ then $y_{i, 0} = \mathrm{true}$ contributes no edges and $f_1(0) = 0, f_3(0) = \tilde{m}_j - 1$, which is valid because all literals in $T_{\mathrm{forced}}$ are already satisfied by every $s_j(q') \in S_j$; symmetrically when $s_i(\tilde{m}_i - 1) = m_i - 1$, $\neg y_{i, m_i} = \mathrm{true}$ gives $f_4(\tilde{m}_i - 1) = 0, f_2(\tilde{m}_i - 1) = \tilde{m}_j - 1$; and since working upward from $z = 0$ shows $y_{j, s_j(0)} \in T_{\mathrm{forced}}$ whenever $s_j(0) \ge 1$, no literal of a surviving value $s_i(p)$ can reach $\neg y_{j, s_j(0)}$, so $f_2, f_3 \ge 0$.) Thus the four conditions $f_1(p) \le q'$, $q' \le f_3(p)$, $f_4(p) \le q'$, $q' \le f_2(p)$ are valid monotone constraints on $[\tilde{m}_i]_0 \times [\tilde{m}_j]_0$. Computing them across all $i < j$ takes $O(\sum_{i < j} m_i m_j) = O(N^2)$ time.

**Claim (Exact 2-SAT projection).** *A tuple $(p_i)_{i \in R} \in \prod_{i \in R} [\tilde{m}_i]_0$ yields values $x_i = s_i(p_i)$ extendable to a satisfying assignment of $\mathcal{F}$ iff $(p_i)_{i \in R}$ satisfies the four constraints $(f_1, f_2, f_3, f_4)$ for every pair $i < j$ in $R$.*

*Proof of Claim.* ($\Rightarrow$) Every edge in $G_{\mathrm{imp}}$ is a valid implication of $\mathcal{F}$. If $x_i = s_i(p_i)$ and $y_{i, s_i(p_i)} \leadsto y_{j, s_j(q')}$, then $x_j = s_j(p_j) \ge s_j(q')$, so $p_j \ge q'$; if $y_{i, s_i(p_i)} \leadsto \neg y_{j, s_j(q')}$, then $x_j < s_j(q')$, so $p_j \le q' - 1$. The $f_4, f_2$ bounds follow identically from $\neg y_{i, s_i(p_i) + 1} = \mathrm{true}$.

($\Leftarrow$) Let $\tau$ be the partial Boolean assignment setting $y_{i, t} = \mathrm{true}$ for $t \le s_i(p_i)$ and $y_{i, t} = \mathrm{false}$ for $t > s_i(p_i)$ for every $i \in R$. Let $L_{\mathrm{T}}$ (resp. $L_{\mathrm{F}}$) be the set of literals of $R$ set to $\mathrm{true}$ (resp. $\mathrm{false}$) by $\tau$. First note that $L_{\mathrm{T}}$ contains no literal of $\neg T_{\mathrm{forced}}$: if $y_{i, t} \in \neg T_{\mathrm{forced}}$ with $t \le s_i(p_i)$, then $y_{i, s_i(p_i)} \to y_{i, t} \leadsto \neg y_{i, t} \to \neg y_{i, s_i(p_i)}$, contradicting $s_i(p_i) \in S_i$; if $\neg y_{i, t} \in \neg T_{\mathrm{forced}}$ with $t > s_i(p_i)$, then $\neg y_{i, s_i(p_i) + 1} \to \neg y_{i, t} \leadsto y_{i, t} \to y_{i, s_i(p_i) + 1}$, again contradicting $s_i(p_i) \in S_i$.

Next, we verify that **no** $\alpha \in L_{\mathrm{T}}$ satisfies $\alpha \leadsto \beta$ for any $\beta \in L_{\mathrm{F}}$:
- *Same variable ($i = j$):* Write $x = s_i(p_i)$. If $\alpha = y_{i, t_1}$ ($t_1 \le x$) and $\beta = y_{i, t_2}$ ($t_2 > x$), then $y_{i, x} \to y_{i, t_1} \leadsto y_{i, t_2} \to y_{i, x+1}$, contradicting $x \in S_i$. If $\alpha = \neg y_{i, t_1}$ ($t_1 > x$) and $\beta = \neg y_{i, t_2}$ ($t_2 \le x$), take the contrapositive. If $\alpha = y_{i, t_1}$ ($t_1 \le x$) and $\beta = \neg y_{i, t_2}$ ($t_2 \le x$), then $y_{i, x} \leadsto \neg y_{i, x}$, contradicting $x \in S_i$. If $\alpha = \neg y_{i, t_1}$ ($t_1 > x$) and $\beta = y_{i, t_2}$ ($t_2 > x$), then $\neg y_{i, x+1} \leadsto y_{i, x+1}$, contradicting $x \in S_i$.
- *Distinct variables ($i \neq j$):* By taking the contrapositive $\neg \beta \leadsto \neg \alpha$ if necessary, assume $i < j$. Write $x = s_i(p_i)$ and $y = s_j(p_j)$.
  1. First observe the *gap-chaining fact*: for any $t_2 > y$ ($t_2 \le m_j - 1$), if $p_j = \tilde{m}_j - 1$ then every $z \in \{t_2, \dots, m_j - 1\}$ lies outside $S_j$; working downward from $z = m_j - 1$ (where $y_{j, m_j} = \mathrm{false} \notin T_{\mathrm{forced}}$, so $y_{j, m_j - 1} \in \neg T_{\mathrm{forced}}$), if $y_{j, z+1} \in \neg T_{\mathrm{forced}}$ then either $y_{j, z} \in \neg T_{\mathrm{forced}}$ or $y_{j, z} \leadsto y_{j, z+1} \leadsto \neg y_{j, z+1} \leadsto \neg y_{j, z}$, so $y_{j, t_2} \in \neg T_{\mathrm{forced}}$! Conversely, if $p_j < \tilde{m}_j - 1$, then for every $z$ with $s_j(p_j) < z < s_j(p_j + 1)$, we have $z \notin S_j$; neither $y_{j, z} \in \neg T_{\mathrm{forced}}$ (else $s_j(p_j + 1) \notin S_j$) nor $y_{j, z+1} \in T_{\mathrm{forced}}$ (else $s_j(p_j) \notin S_j$), so $y_{j, z} \leadsto y_{j, z+1}$! Chaining gives $y_{j, t_2} \leadsto y_{j, s_j(p_j + 1)}$.
  2. If $\alpha = y_{i, t_1}$ ($t_1 \le x$) and $\beta = y_{j, t_2}$ ($t_2 > y$): $p_j = \tilde{m}_j - 1$ yields $y_{i, x} \leadsto y_{j, t_2} \leadsto \neg y_{j, t_2} \leadsto \neg y_{i, x}$, contradicting $x \in S_i$; $p_j < \tilde{m}_j - 1$ yields $y_{i, x} \leadsto y_{j, t_2} \leadsto y_{j, s_j(p_j + 1)}$, so $f_1(p_i) \ge p_j + 1$, contradiction.
  3. If $\alpha = y_{i, t_1}$ ($t_1 \le x$) and $\beta = \neg y_{j, t_2}$ ($t_2 \le y$): $y_{i, x} \to y_{i, t_1} \leadsto \neg y_{j, t_2} \to \neg y_{j, y}$, so $f_3(p_i) \le p_j - 1$, contradiction.
  4. If $\alpha = \neg y_{i, t_1}$ ($t_1 > x$) and $\beta = y_{j, t_2}$ ($t_2 > y$): identically to (2), $p_j = \tilde{m}_j - 1$ puts $\neg y_{i, x+1} \in \neg T_{\mathrm{forced}}$ (contradicting $x \in S_i$), and $p_j < \tilde{m}_j - 1$ gives $f_4(p_i) \ge p_j + 1$, contradiction.
  5. If $\alpha = \neg y_{i, t_1}$ ($t_1 > x$) and $\beta = \neg y_{j, t_2}$ ($t_2 \le y$): $\neg y_{i, x+1} \leadsto \neg y_{j, y}$, so $f_2(p_i) \le p_j - 1$, contradiction.

Finally, extending $\tau$ to $\mathcal{F}$ fails iff the augmented implication graph $G'_{\mathrm{imp}} := G_{\mathrm{imp}} \cup \{\neg \alpha \to \alpha : \alpha \in L_{\mathrm{T}}\}$ has a literal $w$ with $w \leadsto_{G'} \neg w \leadsto_{G'} w$. Consider a shortest path $P$ witnessing $w \leadsto_{G'} \neg w$ and $Q$ witnessing $\neg w \leadsto_{G'} w$. Since $G_{\mathrm{imp}}$ itself has no such pair, at least one of $P, Q$ uses an added edge $\neg \alpha \to \alpha$ ($\alpha \in L_{\mathrm{T}}$). If $P$ uses two added edges $\neg \alpha_1 \to \alpha_1$ and $\neg \alpha_2 \to \alpha_2$, the subpath between them gives $\alpha_1 \leadsto_{G_{\mathrm{imp}}} \neg \alpha_2 \in L_{\mathrm{F}}$, impossible. Thus on the closed walk $P \cdot Q$ (which uses at least one added edge $\neg \alpha \to \alpha$), if there are $\ge 2$ added edges we immediately get $\alpha_1 \leadsto_{G_{\mathrm{imp}}} \neg \alpha_2 \in L_{\mathrm{F}}$; if there is exactly $1$ added edge $\neg \alpha \to \alpha$, the remainder of $P \cdot Q$ gives $\alpha \leadsto_{G_{\mathrm{imp}}} \neg \alpha \in L_{\mathrm{F}}$, also impossible! Therefore $\mathcal{F}$ restricted by $\tau$ is satisfiable (and running Tarjan's algorithm finds the extension in $O(k^2 N)$ time). This proves the Claim.

To finish building $\mathcal{I}'$: for each component $K_a$, compute the set of common surviving blocks $\bigcap_{i \in K_a} b_i(S_i)$ that additionally have at least one surviving value permitted by $U^{(a, c)}_i$ for every $i \in K_a$ (if empty, return unsatisfiable); re-index these blocks to $[L'_a]_0$, restrict each $S_i$ to elements mapping into them (preserving monotonicity of $b_i$ and of all $f_1, \dots, f_4$, since dropping elements from a sorted domain preserves monotonicity), place the projected $(f_1, \dots, f_4)$ constraints for pairs in **distinct** components into $\Psi'$ (at most $4\binom{r}{2} \le 2r^2$ total), and push the projected $(f_1, \dots, f_4)$ constraints for pairs within the **same** component $K_a$ into $\Phi'^{(a, c)}$ (restricted to each block $c$), compressing via Lemma 5(3) so $|\Phi'^{(a, c)}| \le 2|K_a|^2$. Total time is $O(k^2 N^2)$. $\square$

### 6.3 The Three-Way Monotone Lifting Lemma

**Lemma 7 (Three-Way Lifting).** *Let $\pi_1 : [M_1]_0 \to [L_1]_0$ and $\pi_2 : [M_2]_0 \to [L_2]_0$ be surjective monotone maps, and let $f : [M_1]_0 \to \mathbb{Z}$ and $g : [M_2]_0 \to \mathbb{Z}$ be monotone maps. For each $u \in [L_1]_0$, set $\ell_1(u) := \min_{x \in \pi_1^{-1}(u)} f(x)$ and $h_1(u) := \max_{x \in \pi_1^{-1}(u)} f(x)$; for each $v \in [L_2]_0$, set $\ell_2(v) := \min_{y \in \pi_2^{-1}(v)} g(y)$ and $h_2(v) := \max_{y \in \pi_2^{-1}(v)} g(y)$. Then:*
1. *$\ell_1, h_1$ are monotone of sign $s_1 := \mathrm{sgn}(\pi_1)\mathrm{sgn}(f)$, and $\ell_2, h_2$ are monotone of sign $s_2 := \mathrm{sgn}(\pi_2)\mathrm{sgn}(g)$.*
2. *The half-open integer intervals $\{(\ell_2(v), h_2(v)] \cap \mathbb{Z} : v \in [L_2]_0\}$ are pairwise disjoint (some may be empty when $\ell_2(v) = h_2(v)$), and $\{[\ell_1(u), h_1(u)) \cap \mathbb{Z} : u \in [L_1]_0\}$ are pairwise disjoint.*
3. *Define $D_2 := \{u \in [L_1]_0 : \exists v \in [L_2]_0,\ \ell_2(v) < \ell_1(u) \le h_2(v)\}$ with the unique map $\phi_2 : D_2 \to [L_2]_0$ given by $\ell_2(\phi_2(u)) < \ell_1(u) \le h_2(\phi_2(u))$, and define $D_3 := \{v \in [L_2]_0 : \exists u \in [L_1]_0,\ \ell_1(u) \le \ell_2(v) < h_1(u)\}$ with the unique map $\psi_3 : D_3 \to [L_1]_0$ given by $\ell_1(\psi_3(v)) \le \ell_2(v) < h_1(\psi_3(v))$. Both $\phi_2$ (on $D_2$) and $\psi_3$ (on $D_3$) are monotone of sign $s_1 s_2$.*
4. *For every pair $(u, v) \in [L_1]_0 \times [L_2]_0$:*
   - *(Soundness of Branch 1) If $h_1(u) \le \ell_2(v)$, then $f(x) \le g(y)$ for **all** $x \in \pi_1^{-1}(u)$ and $y \in \pi_2^{-1}(v)$.*
   - *(Exhaustiveness) If there exist $x \in \pi_1^{-1}(u)$ and $y \in \pi_2^{-1}(v)$ with $f(x) \le g(y)$, then at least one of the following three conditions holds: **(1)** $h_1(u) \le \ell_2(v)$; **(2)** $u \in D_2$ and $v = \phi_2(u)$; **(3)** $v \in D_3$ and $u = \psi_3(v)$.*
5. *Computing $(\ell_1, h_1, \ell_2, h_2, D_2, \phi_2, D_3, \psi_3)$ takes $O((M_1 + M_2) \log(L_1 + L_2))$ time.*

*Proof.*
(1) Every $\pi_1^{-1}(u)$ is non-empty by surjectivity. If $u < u'$, then for any $x \in \pi_1^{-1}(u)$ and $x' \in \pi_1^{-1}(u')$, we have $x < x'$ if $\mathrm{sgn}(\pi_1) = +1$ and $x > x'$ if $\mathrm{sgn}(\pi_1) = -1$. Applying $f$, we obtain $h_1(u) \le \ell_1(u')$ when $s_1 = +1$, and $h_1(u') \le \ell_1(u)$ when $s_1 = -1$. Combined with $\ell_1(u) \le h_1(u)$, this proves (1) and also shows for $u < u'$ that $[\ell_1(u), h_1(u))$ and $[\ell_1(u'), h_1(u'))$ are disjoint (since $h_1(u) \le \ell_1(u')$ when $s_1 = +1$, and $h_1(u') \le \ell_1(u)$ when $s_1 = -1$), proving (2) symmetrically for $(\ell_2(v), h_2(v)]$.

(3) Uniqueness follows immediately from (2). Take $u < u'$ in $D_2$, and let $v = \phi_2(u)$, $v' = \phi_2(u')$. If $s_1 = +1$ then $\ell_1(u) \le \ell_1(u')$; since the non-empty intervals $(\ell_2(w), h_2(w)]$ are ordered from left to right if $s_2 = +1$ and right to left if $s_2 = -1$, we get $v \le v'$ if $s_2 = +1$ and $v \ge v'$ if $s_2 = -1$. If $s_1 = -1$ then $\ell_1(u) \ge \ell_1(u')$, giving the reversed comparison; thus $\phi_2$ is monotone of sign $s_1 s_2$. The argument for $\psi_3$ is identical.

(4) If $h_1(u) \le \ell_2(v)$, then $f(x) \le h_1(u) \le \ell_2(v) \le g(y)$ for all $x \in \pi_1^{-1}(u), y \in \pi_2^{-1}(v)$. For exhaustiveness, suppose $\ell_1(u) \le f(x) \le g(y) \le h_2(v)$, and suppose (1) fails (so $\ell_2(v) < h_1(u)$) and (2) fails. Since $\ell_1(u) \le h_2(v)$ and (2) fails, we must have $\ell_1(u) \le \ell_2(v)$. Combining with $\ell_2(v) < h_1(u)$ yields $\ell_1(u) \le \ell_2(v) < h_1(u)$, which is precisely (3).

(5) Scanning $\pi_1, \pi_2$ takes $O(M_1 + M_2)$ time; sorting the non-empty disjoint intervals and running binary search for each $\ell_1(u)$ and $\ell_2(v)$ takes $O((L_1 + L_2) \log(L_1 + L_2))$ time. $\square$

### 6.4 Steps B and B2.1–B2.3: Reduction to Disjoint In-Trees

After Step A (with $q \ge 1$ and $r$ blocked variables, $|\Psi'| \le 2r^2$), a **branch state** $\mathcal{S} = ((m_i), (K_a, L_a, (b_i)), \Phi, \mathcal{E}_{\mathrm{keep}}, \mathcal{E}_{\mathrm{sep}}, \mathcal{E}_{\mathrm{det}})$ stores:
- the current $r$ blocked variables partitioned into $q$ components $K_0, \dots, K_{q-1}$ (each $b_i : [m_i]_0 \to [L_a]_0$ non-decreasing surjective) and compressed intra-block constraints $\Phi^{(a, c)}$ ($|\Phi^{(a, c)}| \le 2|K_a|^2$);
- $\mathcal{E}_{\mathrm{keep}}$: monotone constraints $(i, f, j, g)$ between variables $i \in K_a, j \in K_b$ in **distinct** components ($a \neq b$);
- $\mathcal{E}_{\mathrm{sep}}$: monotone constraints $(a, f, b, g)$ directly on the block indices $(c_a, c_b) \in [L_a]_0 \times [L_b]_0$ ($a \neq b$);
- $\mathcal{E}_{\mathrm{det}}$: at most one **functional edge** $(a \to b, \phi)$ per ordered pair $(a, b)$ ($a \neq b$), where $\phi : [L_a]_0 \to [L_b]_0$ is a **surjective monotone** map asserting $c_b = \phi(c_a)$.

Whenever we restrict any subset of components $a$ to allowed block subsets $A_a \subseteq [L_a]_0$, the subroutine `RestrictBlocks` repeatedly removes any $u \in A_a$ with $\phi(u) \notin A_b$ and shrinks $A_b \leftarrow A_b \cap \phi(A_a)$ across all $(a \to b, \phi) \in \mathcal{E}_{\mathrm{det}}$ until a fixed point is reached (returning `FAIL` if any $A_a$ becomes empty), then re-indexes each $A_a$ to $[|A_a|]_0$, drops the deleted blocks from every $x_i$ ($i \in K_a$), and restricts all maps in $\Phi, \mathcal{E}_{\mathrm{keep}}, \mathcal{E}_{\mathrm{sep}}, \mathcal{E}_{\mathrm{det}}$ accordingly. Because at most $\sum_a L_a \le N$ blocks are ever deleted and each scan takes $O(r^2 N)$ time, `RestrictBlocks` runs in $O(r^2 N^2)$ time, preserves monotonicity of every map, restores surjectivity of every edge in $\mathcal{E}_{\mathrm{det}}$, and preserves the exact set of solutions satisfying $c_a \in A_a$. When adding a new functional constraint $c_a \in D$ and $c_b = \phi(c_a)$ ($a \neq b$): if $(a \to b, \phi_{\mathrm{old}})$ already exists in $\mathcal{E}_{\mathrm{det}}$, we instead restrict $c_a$ to $\{u \in D : \phi_{\mathrm{old}}(u) = \phi(u)\}$; otherwise we insert $(a \to b, \phi)$ and call `RestrictBlocks` with $A_a = D$. Thus $|\mathcal{E}_{\mathrm{det}}| \le q(q-1) \le r^2$ at all times. Also note that composing any directed path $a \leadsto b$ in $\mathcal{E}_{\mathrm{det}}$ yields a surjective monotone function $\phi_{a \leadsto b} : [L_a]_0 \to [L_b]_0$ asserting $c_b = \phi_{a \leadsto b}(c_a)$.

**Step B (Branching on $\Psi'$).** Initialize $\mathcal{S}$ with $\mathcal{E}_{\mathrm{keep}} = \mathcal{E}_{\mathrm{sep}} = \mathcal{E}_{\mathrm{det}} = \emptyset$. Process each constraint $e = (i, f, j, g) \in \Psi'$ ($i \in K_a, j \in K_b, a \neq b$) sequentially, applying Lemma 7 to $b_i, f$ and $b_j, g$ (restricted to the current surviving domains of $x_i, x_j$):
- *Branch 1:* add $(a, h_1, b, \ell_2)$ to $\mathcal{E}_{\mathrm{sep}}$ (and drop $e$).
- *Branch 2:* add $e$ to $\mathcal{E}_{\mathrm{keep}}$, and add functional edge $(a \to b, \phi_2)$ restricted to $D_2$ (if $D_2 \neq \emptyset$).
- *Branch 3:* add $e$ to $\mathcal{E}_{\mathrm{keep}}$, and add functional edge $(b \to a, \psi_3)$ restricted to $D_3$ (if $D_3 \neq \emptyset$).

At the end of Step B, every surviving state $\mathcal{S}$ satisfies $|\mathcal{E}_{\mathrm{keep}}| + |\mathcal{E}_{\mathrm{sep}}| \le |\Psi'| \le 2r^2$, and every constraint in $\mathcal{E}_{\mathrm{keep}}$ connects two components already joined by a directed edge in $\mathcal{E}_{\mathrm{det}}$.

**Step B2 (In-tree normalization).** Given $\mathcal{S}$, repeatedly apply the first applicable rule below:
- **Rule B2.1 (Contract an SCC):** If $([q]_0, \mathcal{E}_{\mathrm{det}})$ has two distinct components $a \neq b$ that are mutually reachable, compute composed surjective monotone maps $\phi_{ab} : [L_a]_0 \to [L_b]_0$ and $\phi_{ba} : [L_b]_0 \to [L_a]_0$. Call `RestrictBlocks` restricting $a$ to $\{u : \phi_{ba}(\phi_{ab}(u)) = u\}$ and $b$ to its image. Recompute $\phi_{ab}, \phi_{ba}$: now $L_a = L_b$ and $\phi_{ab} = \phi_{ba}^{-1}$ is a monotone bijection on $[L_a]_0$—either the identity or the order reversal $c \mapsto L_a - 1 - c$ (when $L_a \ge 2$ and $\phi_{ba}(0) > \phi_{ba}(L_a - 1)$). Merge $K_b$ into $K_a$:
  - If $\phi_{ba}$ is the reversal, reverse the linear order of $[m_v]_0$ ($x \mapsto m_v - 1 - x$) for every $v \in K_b$, simultaneously reversing every unary mask and monotone array indexed by $v$ (both in $\Phi^{(b, \cdot)}$ and in $\mathcal{E}_{\mathrm{keep}}$). Set $b'_v(x) := \phi_{ba}(b_v(x))$ (using the reversed domain if flipped); then $b'_v : [m_v]_0 \to [L_a]_0$ is non-decreasing and surjective, and the blocks are aligned with $K_a$.
  - Move all constraints in $\mathcal{E}_{\mathrm{keep}}$ with both endpoints in $K_a \cup K_b$ into $\Phi^{(a, c)}$ (restricted to each block $c \in [L_a]_0$), combine with $\Phi^{(b, \phi_{ab}(c))}$ (with domains reversed if flipped), and re-compress via Lemma 5(3).
  - For every $(u, f, v, g) \in \mathcal{E}_{\mathrm{sep}}$, substitute $c_b = \phi_{ab}(c_a)$ (replacing $f$ by $f \circ \phi_{ab}$ when $u = b$, and $g$ by $g \circ \phi_{ab}$ when $v = b$; both remain monotone). Drop any resulting self-constraint $(a, f', a, g')$ after restricting $c_a$ to $\{c : f'(c) \le g'(c)\}$.
  - Redirect every edge of $\mathcal{E}_{\mathrm{det}}$ incident to $b$ through $\phi_{ab}$ or $\phi_{ba}$ (converting edges between $a$ and $b$ into restrictions $\{c : \phi(c) = \phi_{ab}(c)\}$ or $\{c : \psi(\phi_{ab}(c)) = c\}$ on $c_a$, and intersecting parallel edges) and call `RestrictBlocks`. (Here $q$ drops by $1$, while $|\mathcal{E}_{\mathrm{sep}}|$ does not increase.)
- **Rule B2.2 (Break multi-sink reachability):** Now $([q]_0, \mathcal{E}_{\mathrm{det}})$ is a DAG. Let $S \subseteq [q]_0$ be its set of sinks (out-degree $0$). If some node $a$ can reach two distinct sinks $s_1 \neq s_2$, compute surjective monotone maps $\phi_1 = \phi_{a \leadsto s_1} : [L_a]_0 \to [L_{s_1}]_0$ and $\phi_2 = \phi_{a \leadsto s_2} : [L_a]_0 \to [L_{s_2}]_0$. For each $u \in [L_{s_1}]_0$, let $\alpha_1(u) := \min \phi_1^{-1}(u)$; for each $v \in [L_{s_2}]_0$, let $\alpha_2(v) := \min \phi_2^{-1}(v)$. Note $\alpha_1$ has sign $\mathrm{sgn}(\phi_1)$ and $\alpha_2$ has sign $\mathrm{sgn}(\phi_2)$, so $\psi_1(u) := \phi_2(\alpha_1(u))$ and $\psi_2(v) := \phi_1(\alpha_2(v))$ are monotone of sign $\mathrm{sgn}(\phi_1)\mathrm{sgn}(\phi_2)$. Branch 2-way:
  - *Branch 1:* add functional edge $(s_1 \to s_2, \psi_1)$ on $[L_{s_1}]_0$.
  - *Branch 2:* add functional edge $(s_2 \to s_1, \psi_2)$ on $[L_{s_2}]_0$.
- **Rule B2.3 (Lift a cross-tree separated constraint):** Now every node $a \in [q]_0$ reaches a **unique** sink $s(a) \in S$. If there exists $e = (a, f, b, g) \in \mathcal{E}_{\mathrm{sep}}$ with $r_1 := s(a) \neq s(b) =: r_2$ and $(a, b) \neq (r_1, r_2)$, set $\pi_a := \phi_{a \leadsto r_1}$ ($\mathrm{id}$ if $a = r_1$) and $\pi_b := \phi_{b \leadsto r_2}$ ($\mathrm{id}$ if $b = r_2$). Apply Lemma 7 to $\pi_a, f$ and $\pi_b, g$, and branch 3-way:
  - *Branch 1:* replace $e$ in $\mathcal{E}_{\mathrm{sep}}$ by $(r_1, h_1, r_2, \ell_2)$.
  - *Branch 2:* keep $e$ in $\mathcal{E}_{\mathrm{sep}}$, and add functional edge $(r_1 \to r_2, \phi_2)$ on $D_2$ (if $D_2 \neq \emptyset$).
  - *Branch 3:* keep $e$ in $\mathcal{E}_{\mathrm{sep}}$, and add functional edge $(r_2 \to r_1, \psi_3)$ on $D_3$ (if $D_3 \neq \emptyset$).

**Lemma 8 (Correctness & Size of Steps B–B2).** *Steps B–B2 terminate on every input $\mathcal{I}'$ (with $r \ge 1$ blocked variables), producing at most $B(r) := 3^{2r^2}(4r^2 + 1)^{2r}$ surviving terminal states and visiting at most $7r^3 B(r)$ intermediate nodes (each taking $O(r^2 N^2)$ time). Every terminal state is a DAG partitioned into disjoint weakly connected components $\{T_s\}_{s \in S}$, each with a unique sink $s$, such that all constraints of $\mathcal{E}_{\mathrm{keep}}$ lie within single trees $T_s$ and all constraints of $\mathcal{E}_{\mathrm{sep}}$ between distinct trees $T_s, T_{s'}$ are solely between the roots $(s, s')$. Moreover, $\mathcal{I}'$ is satisfiable iff at least one terminal state is satisfiable (with solutions preserved bijectively up to the recorded domain reversals and restrictions).*

*Proof.* **Soundness & completeness of each rule:** Step B and Rule B2.3 follow directly from Lemma 7(4) (note that Branch 1 replaces $e$ by the strictly sufficient condition $h_1(u) \le \ell_2(v)$, while Branches 2–3 keep $e$ and only add the functional edge, and every solution of $e$ lies in one of the three branches). Rule B2.1 preserves exact satisfiability because every solution satisfies $c_b = \phi_{ab}(c_a)$ and $c_a = \phi_{ba}(c_b)$, hence $\phi_{ba}(\phi_{ab}(c_a)) = c_a$, and reversing a variable's domain order together with all its arrays preserves all inequalities and monotonicity. For Rule B2.2, soundness is immediate (we only add a constraint); for completeness, any solution has $c_a \in \phi_1^{-1}(u) \cap \phi_2^{-1}(v)$ (where $u = c_{s_1}, v = c_{s_2}$), both of which are contiguous intervals $[\alpha_1(u), \beta_1(u)]$ and $[\alpha_2(v), \beta_2(v)]$. If $\alpha_2(v) \le \alpha_1(u)$, then $\alpha_2(v) \le \alpha_1(u) \le c_a \le \beta_2(v)$, so $\alpha_1(u) \in \phi_2^{-1}(v)$ and $v = \phi_2(\alpha_1(u)) = \psi_1(u)$; if $\alpha_1(u) < \alpha_2(v)$, then symmetrically $u = \phi_1(\alpha_2(v)) = \psi_2(v)$.

**Termination & leaf bound:** Step B creates a tree of depth $\le |\Psi'| \le 2r^2$ and at most $3^{2r^2}$ leaves, each with $|\mathcal{E}_{\mathrm{sep}}| \le 2r^2$ (note none of Rules B2.1–B2.3 ever increases $|\mathcal{E}_{\mathrm{sep}}|$). For Step B2, let $t_{\mathrm{scc}} \in \{1, \dots, q\}$ be the number of sink SCCs of $([q]_0, \mathcal{E}_{\mathrm{det}})$, set $P := q + t_{\mathrm{scc}} \in \{2, \dots, 2r\}$, and when $([q]_0, \mathcal{E}_{\mathrm{det}})$ is a DAG with unique sinks let $M \le |\mathcal{E}_{\mathrm{sep}}| \le 2r^2$ be the number of pending constraints in $\mathcal{E}_{\mathrm{sep}}$ eligible for Rule B2.3 (else $M := 0$):
- Rule B2.1 produces $1$ child; contracting two vertices of the same SCC leaves the condensation DAG isomorphic, so $t_{\mathrm{scc}}$ is unchanged while $q$ decreases by $1$, reducing $P$ by $1$.
- Rule B2.2 produces $\le 2$ children; adding a directed edge between two distinct sinks of a DAG creates no cycle (the target has out-degree $0$) and eliminates the source sink without creating any new sink, so $q$ is unchanged and $t_{\mathrm{scc}}$ drops by $1$, reducing $P$ by $1$.
- Rule B2.3 produces $1$ child with $P$ unchanged and $M$ reduced by $1$ (Branch 1), plus $\le 2$ children that add an edge between two distinct sinks $r_1 \neq r_2$, reducing $P$ by $1$ (Branches 2–3).

Hence the maximum number of leaves $L(P, M)$ of a Step B2 subtree starting from $(P, M)$ satisfies $L(2, 0) = 1$, $L(P, M) \le L(P, M - 1) + 2 L(P - 1, 2r^2)$ (when $M \ge 1$), and $L(P, 0) \le 2 L(P - 1, 2r^2)$ (when Rule B2.1/B2.2 applies) or $1$. Unrolling $M$ gives $L(P, 2r^2) \le 1 + 4r^2 L(P - 1, 2r^2) \le (4r^2 + 1) L(P - 1, 2r^2)$, so $L(2r, 2r^2) \le (4r^2 + 1)^{2r - 2} \le (4r^2 + 1)^{2r}$. The depth of Step B2 is at most $(2r)(2r^2 + 1) \le 6r^3$ (for $r \ge 1$), and every intermediate node does $O(r^2 N^2)$ work (SCCs, BFS compositions, `RestrictBlocks`, `compress_intra`, and Lemma 7). Combining with Step B (at most $\frac{3}{2} \cdot 3^{2r^2} \le B(r)$ internal nodes) yields at most $B(r)$ terminal leaves and at most $(6r^3 + 1) B(r) \le 7r^3 B(r)$ intermediate nodes. The structural property of every terminal state holds because none of Rules B2.1–B2.3 applies, and every edge of $\mathcal{E}_{\mathrm{keep}}$ has a companion edge in $\mathcal{E}_{\mathrm{det}}$ (so both endpoints lie in the same $T_s$). $\square$

### 6.5 Steps B2.4–B2.5: Additive Tree Decomposition and Runtime Bound

Let $\mathcal{S}$ be a terminal state of Step B2 with trees $\{T_s\}_{s \in S}$.

- **Step B2.4 (Additive slicing & recursion):** For each sink $s \in S$:
  For every $a \in T_s$, fix one composed surjective monotone map $\pi_a := \phi_{a \leadsto s} : [L_a]_0 \to [L_s]_0$ ($\pi_s = \mathrm{id}$). For each root block $c^* \in [L_s]_0$, let $W_a(c^*) := \pi_a^{-1}(c^*) \subseteq [L_a]_0$ (non-empty contiguous interval, as $\pi_a$ is surjective monotone). Construct a `Block2SAT-CSP` sub-instance $\mathcal{I}_{s, c^*}$ on the variable set $V_s := \bigcup_{a \in T_s} K_a$:
  1. Restrict each variable $v \in K_a$ ($a \in T_s$) to $\bigcup_{c \in W_a(c^*)} B_v(c)$ (preserving order; re-index to $[m^{(s, c^*)}_v]_0$).
  2. **Unblock $K_s$:** the components of $\mathcal{I}_{s, c^*}$ are $\{K_a : a \in T_s \setminus \{s\}\}$, each keeping its blocks $W_a(c^*)$ (re-indexed to $[|W_a(c^*)|]_0$) and corresponding intra-block constraints $\Phi^{(a, c)}$ ($c \in W_a(c^*)$).
  3. Because $W_s(c^*) = \{c^*\}$ is a single block, every $v \in K_s$ has domain equal to $B_v(c^*)$: move the intra-block unary masks $U^{(s, c^*)}_v$ into the global unary masks of $\mathcal{I}_{s, c^*}$, and move $\Phi^{(s, c^*)}$ into the global monotone constraints $\Psi_{s, c^*}$.
  4. Into $\Psi_{s, c^*}$, also insert: (a) every constraint in $\mathcal{E}_{\mathrm{keep}}$ inside $T_s$ (restricted to the new domains); (b) every constraint $(a, f, b, g) \in \mathcal{E}_{\mathrm{sep}}$ with $a, b \in T_s$, written as $f(b_{v_a}(x_{v_a})) \le g(b_{v_b}(x_{v_b}))$ for the first variables $v_a \in K_a, v_b \in K_b$; and (c) every functional edge $(a \to b, \phi) \in \mathcal{E}_{\mathrm{det}}$ with $a, b \in T_s$, written as $\phi(b_{v_a}(x_{v_a})) \le b_{v_b}(x_{v_b})$ and $b_{v_b}(x_{v_b}) \le \phi(b_{v_a}(x_{v_a}))$. (Keeping all edges of $\mathcal{E}_{\mathrm{det}}$ enforces consistency across distinct directed paths in $T_s$ when $T_s$ is a DAG rather than a tree; all compositions remain monotone because $b_{v_a}, b_{v_b}$ are non-decreasing and $f, g, \phi$ are monotone.)

  Recursively solve $\mathcal{I}_{s, c^*}$. Let $R_s \subseteq [L_s]_0$ be the set of $c^*$ for which $\mathcal{I}_{s, c^*}$ is satisfiable (storing one witness assignment $w_{s, c^*}$ on $V_s$). If $R_s = \emptyset$ for any $s \in S$, reject $\mathcal{S}$.

- **Step B2.5 (Final root 2-SAT):** Form a pure monotone 2-SAT instance with one variable $c_s \in R_s$ for each $s \in S$ (re-indexed to $[|R_s|]_0$) and all cross-tree constraints $(s, f|_{R_s}, s', g|_{R_{s'}}) \in \mathcal{E}_{\mathrm{sep}}$ ($s \neq s'$ in $S$). Solve in $O(r^2 N)$ time via Lemma 5 and Tarjan's algorithm. If satisfiable with solution $(c_s^*)_{s \in S}$, combine the disjoint witnesses $\{w_{s, c_s^*}\}_{s \in S}$ (undoing recorded domain reversals/restrictions) and return; otherwise reject $\mathcal{S}$.

**Theorem 2 (`Block2SAT-CSP` is in $\mathsf{FPT}$).** *Given a `Block2SAT-CSP` instance $\mathcal{I}$ with $k$ variables, $r$ blocked variables, total domain size $N$, and $|\Psi| \le 10k^2$, the recursive algorithm (Steps A, B, B2.1–B2.5) decides satisfiability (and returns a satisfying assignment when one exists) in time $2^{O(k^3)} \cdot N^2$ (more precisely $2^{O(k \cdot r^2)} \cdot k^2 N^2$).*

*Proof.* **Correctness:** By induction on $r$. For $r = 0$ ($q = 0$), Lemma 6 decides $\mathcal{I}$ directly. For $r \ge 1$, Lemma 6 and Lemma 8 reduce $\mathcal{I}$ to testing the terminal states $\mathcal{S}$. In a terminal state $\mathcal{S}$, the variables partition into disjoint sets $\{V_s\}_{s \in S}$, and by Lemma 8 the only constraints linking distinct trees are the cross-tree root constraints in $\mathcal{E}_{\mathrm{sep}}$. Once a tuple $(c_s^*)_{s \in S}$ is fixed, $\mathcal{S}$ admits a solution extending $(c_s^*)$ iff $(c_s^*)$ satisfies all cross-tree root constraints in $\mathcal{E}_{\mathrm{sep}}$ and, for each $s \in S$, the constraints inside $T_s$ admit a solution on $V_s$ with $c_s = c_s^*$. Any such solution on $V_s$ automatically satisfies $\pi_a(c_a) = c_s^*$ for every $a \in T_s$ (by induction along the path defining $\pi_a$ using $\mathcal{E}_{\mathrm{det}}$), so $c_a \in W_a(c_s^*)$, hence it satisfies $\mathcal{I}_{s, c_s^*}$. Conversely, any solution of $\mathcal{I}_{s, c_s^*}$ has $c_s = c_s^*$, satisfies all intra-block constraints of $K_s$ (at $c_s^*$) and of all $K_a$ ($a \in T_s \setminus \{s\}$), and satisfies every constraint of $\mathcal{E}_{\mathrm{keep}}, \mathcal{E}_{\mathrm{sep}}, \mathcal{E}_{\mathrm{det}}$ inside $T_s$. By the induction hypothesis (applicable because the number of blocked variables in $\mathcal{I}_{s, c^*}$ is $r_{s, c^*} = |V_s \setminus K_s| \le r - |K_s| \le r - 1$, as $K_s$ is non-empty), $c^* \in R_s$ iff $\mathcal{I}_{s, c^*}$ is satisfiable. Thus Step B2.5 succeeds iff $\mathcal{S}$ is satisfiable.

**Size invariant & runtime:** In every sub-instance $\mathcal{I}_{s, c^*}$, the total number of variables is $k_{s, c^*} = |V_s| \le r \le k$, the intra-block constraints remain compressed ($|\Phi^{(a, c)}| \le 2|K_a|^2$), and the number of global constraints is
$$|\Psi_{s, c^*}| \le |\Phi^{(s, c^*)}| + |\mathcal{E}_{\mathrm{keep}}| + |\mathcal{E}_{\mathrm{sep}}| + 2|\mathcal{E}_{\mathrm{det}}| \le 2r^2 + 2r^2 + 2r^2 = 6r^2 \le 10 k^2.$$
Crucially, for a fixed terminal state $\mathcal{S}$ (with variable domain sizes $m'_i$, $\sum_i m'_i \le N' \le N$), let $N_{s, c^*} := \sum_{v \in V_s} m^{(s, c^*)}_v$ be the total domain size of $\mathcal{I}_{s, c^*}$. For each $s \in S$ and each $a \in T_s$, the sets $\{W_a(c^*) : c^* \in [L_s]_0\}$ partition $[L_a]_0$, so the sets $\{\bigcup_{c \in W_a(c^*)} B_v(c) : c^* \in [L_s]_0\}$ partition $[m'_v]_0$. Since the sets $\{V_s : s \in S\}$ are pairwise disjoint,
$$\sum_{s \in S} \sum_{c^* \in [L_s]_0} N_{s, c^*} = \sum_{s \in S} \sum_{v \in V_s} m'_v \le N.$$
Also, note that if $N = 0$ no recursion happens; if $N \ge 1$ and $N_{s, c^*} \ge 1$, building all $\mathcal{I}_{s, c^*}$ and running Step B2.5 takes at most $O(r^2 N^2)$ time per terminal state.

Fix an outer bound $k \ge 1$, and let $\tau(r, N)$ be the worst-case runtime on an instance with $\le k$ variables, $r \le k$ blocked variables, total domain size $N \ge 1$, and $|\Psi| \le 10k^2$ (allowing $|\Psi| \le 6r^2$ inside recursive calls, always bounded by $10k^2$). Let $c_0 \ge 1$ be an absolute constant bounding the hidden factors in Lemmas 6, 8, and Steps B2.4–B2.5. Then:
$$\tau(0, N) \le c_0 k^2 N^2,$$
and for $r \ge 1$, using $\sum_{s, c^*} N_{s, c^*}^2 \le \bigl(\sum_{s, c^*} N_{s, c^*}\bigr)^2 \le N^2$:
$$\tau(r, N) \le c_0 k^2 N^2 + c_0 \cdot 7r^3 B(r) \cdot r^2 N^2 + B(r) \max_{\sum N_{s, c^*} \le N} \sum_{s, c^*} \tau(r - 1, N_{s, c^*}).$$
Inductively verify $\tau(r, N) \le F(r) \cdot k^2 N^2$, with $F(0) = c_0$ and $F(r) := c_0 + 7 c_0 r^3 B(r) + B(r) F(r - 1)$ (using $r^2 \le k^2$):
$$\tau(r, N) \le \bigl(c_0 + 7 c_0 r^3 B(r)\bigr) k^2 N^2 + B(r) F(r - 1) k^2 \sum_{s, c^*} N_{s, c^*}^2 \le F(r) k^2 N^2.$$
Since $B(j) = 3^{2j^2}(4j^2 + 1)^{2j} = 2^{O(j^2)}$, we have $F(r) \le (8 c_0 r^3)^r \prod_{j=1}^r B(j) = 2^{O(r^3)}$. (Notice $k$ stays fixed throughout the recursion as the outer upper bound on variable count, while $|\Psi_{s, c^*}| \le 6r^2 \le 10k^2$, $k_{s, c^*} \le r \le k$, and $r_{s, c^*} \le r - 1$; witness reconstruction takes $O(k^2 N)$ at each active call along the single accepting root-to-leaf path, absorbed into the same bound.) $\square$

---

## 7. Part IV: Proof of Theorem 1 & Sanity Check

*Proof of Theorem 1.* Given $(\mathcal{P}, k)$ with $|\mathcal{P}| = n$:
- If $n = 0$, return `YES` iff $k = 0$.
- Step 0 runs in $O(n \log n)$ coordinate comparisons plus $O(n^2)$ time; if it does not already terminate, we have $2 \le k \le n$ and a containment-free instance on $\{1, \dots, 2n\}^2$ with all paths having $\ge 1$ grid edge.
- Step 1 runs in $O(n^2)$ time; if $|A| \ge k$ we return a size-$k$ independent set, else $|R_A|, |C_A| \le k - 1$.
- Step 2 runs in $O(n^2)$ time and produces $\le 12k^2$ chains covering a $\Phi$-minimizing solution (if one exists) by Lemmas 2–3.
- Steps 3–4 (Lemma 4) construct at most $(48k^6)^k = 2^{O(k \log k)}$ `Block2SAT-CSP` instances, each with $k$ variables, $r \le k$ blocked variables, total domain size $N \le kn$, and $|\Psi| \le 3k \le 10k^2$, taking $O(k^2 n)$ time to build each instance.
- Calling Theorem 2 on each instance takes $2^{O(k^3)} \cdot k^2 (kn)^2 = 2^{O(k^3)} \cdot n^2$ time. (And note the initial $O(n \log n)$ is bounded by $O(n^2)$.)
- Multiplying by $2^{O(k \log k)}$ preserves the total runtime $2^{O(k^3)} \cdot n^2$. By Lemma 4 and Theorem 2, the algorithm returns `YES` together with $k$ distinct pairwise edge-disjoint paths (re-attaching $Z$ and mapping back to original input indices) iff $\mathcal{P}$ contains an independent set of size $k$. $\square$

*(Remark on the boundary to $\mathsf{W}[1]$-hard superclasses:* This proof does **not** extend to $B_2$-EPG or unit $2$-track graphs (where MIS is $\mathsf{W}[1]$-hard): a $2$-bend path bridging two anchored rows $r_1, r_2 \in R_A$ can couple two unrelated horizontal coordinates at an unanchored column $c$, so shortening its segment on $r_1$ modifies its segment on $r_2$, breaking Lemma 2; likewise in $B_1$-VPG (vertex intersection), a vertical arm on an unanchored column $c \notin C_A$ crosses paths on other anchored rows $r' \in R_A$, breaking Lemma 1(2). Thus the sharp parameterized-complexity boundary sits directly between $B_1$-EPG ($\mathsf{FPT}$, all four shapes) and $B_2$-EPG ($\mathsf{W}[1]$-hard).*

---

## 8. Exact Zero-Float Verification Receipt

- **Command:** `python3 -I -u targets/bougeret-1510.00598-b1epg-mis-fpt/notes/n3-atk-2-verify.py` (isolated pure-stdlib mode, zero floats/complex/`/` AST-checked)
- **Exit code:** `0` (`2m27s`, `2026-12-29T20:58:55Z`)
- **Verbatim stdout:**
```text
[1/6] ast_zero_float:     PASS (0 float/complex literals or refs, 0 `/` ops, 100% stdlib)
[2/6] encode_mono_le:     PASS (2000 random monotone pairs incl. self-constraints)
[3/6] three_way_lift:     PASS (3000 random lifting instances, exact exhaustiveness + soundness)
[4/6] pathological_b2s:   PASS (anti-monotone SCC flip, multi-sink diamond, Rule B2.3 a2b/b2a, 3-level nested N=288)
[5/6] fuzz_b2s:           PASS (sat=1334, unsat=2116, total=3450)
[6a/6] pathological_b1epg: PASS (0-edge, huge 1e18, duplicates, containment, 4-corner, eq-rect, sandwich, Pair4 k=6, Mirsky k=3)
[6b/6] fuzz_b1epg:        PASS (tested=808, ALL greedy |A|<k, yes=126, no=682)
COVERAGE STATS: {'step_a_calls': 3731128, 'step_a_gap_elims': 214, 'step_a_unblocked_elims': 969, 'intra_compress_calls': 74667, 'b_sep': 2761, 'b_a2b': 288, 'b_b2a': 1827, 'b21_merges_noflip': 630, 'b21_merges_flip': 225, 'b22_multisink': 131, 'b23_sep': 863, 'b23_a2b': 35, 'b23_b2a': 48, 'b24_rec_calls': 5040, 'max_rec_depth': 4, 'mirsky_pruned_paths': 7, 'mirsky_max_height': 3, 'mirsky_multi_chain_buckets': 13, 'b1epg_shared_col_comps': 11661, 'b1epg_shared_row_comps': 339}
ALL CHECKS PASSED: B1_EPG_MIS_FPT_VERIFY_PASS
```
