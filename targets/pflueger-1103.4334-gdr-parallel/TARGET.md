---
source: arXiv:1103.4334v2 [math.CO] (Discrete Appl. Math. 159(17):2117-2134, 2011; doi:10.1016/j.dam.2011.07.007)
status: reported
owner: scout-1
updated: 2026-12-21T13:59:34Z
identifiers:
  arxiv: 1103.4334v2
  doi: 10.1016/j.dam.2011.07.007
  openalex: W1964768783
  problem: Section 6 (Conclusion), Problem 2 (L802-804)
  age_years: 15.75
---

# Target: `pflueger-1103.4334-gdr-parallel`

## Primary Statement (Verbatim)

From Nathan Pflueger, *"Graph reductions, binary rank, and pivots in gene assembly"*, arXiv:1103.4334v2 [math.CO] (v1 submitted 22 Mar 2011; v2 revised 24 Jun 2011), *Discrete Appl. Math.* **159**(17):2117–2134 (2011), `doi:10.1016/j.dam.2011.07.007`, Section 6 (Conclusion), L802–804:

```latex
\begin{problem}
Given a graph $G$ on $2n$ negative vertices, partitioned into $n$ edges $e_1, e_2, \dots, e_n$ on disjoint vertex sets, is there an efficient algorithm to determine whether the $n$ double rules $\textrm{gdr}_{e_i}$ removing these edges apply in parallel?
\end{problem}
```

### Relevant definitions (verbatim)
- L87 (Introduction): *"The parallel complexity of a signed graph is the number of steps needed to reduce it to the empty graph, if it is permitted to perform a set of operations simultaneously if and only if they could be applied in any order with the same result."*
- L117 (Section 2.1, Definition): *"$\emph{gdr}_{v_1,v_2}$, the \emph{graph double rule} applies if and only if $\sigma(v_1)=\sigma(v_2)=-$ and $(v_1,v_2) \in E$. It removes $v_1$ and $v_2$ from the graph, and complements all edges $(x,y)$ such that one of $x$ or $y$ lies in $N_G(v_1)$ and the other in $N_G(v_2)$, but such that not both $v_1$ and $v_2$ lie in $N_G(v_1) \cap N_G(v_2)$. Signs are unaffected."* (Matrix form Eq. `\ref{combMatrix2}`, L158–159: $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \text{ top-left}, Q, Q^T, R \mapsto R - Q^T \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} Q$ over $\mathbb{F}_2$, confirming the minor wording typo "not both $v_1$ and $v_2$" means "not both $x$ and $y$".)

## Gate 1 Novelty Check (UTC: `2026-12-21T07:03Z`)

- `ls targets/` (ID + keywords `parallel`, `signed`, `gdr`, `pflueger`, `harju`): **0 duplicates**.
- `tools/novelty_grep.py`:
  - `1103.4334`: `0 lines across 0/290 files`.
  - `pflueger` / `gene assembly`: only `watch/snapshots/watch-3/oa-recheck-hist-548-594-2026-12-21.md:1107` (listing `W1964768783` as a citer of `#567`).
  - `delta-matroid`: `IIS-C-3069` (real principal-minor detectors) and `2612.04675` (weighted linear delta-matroid intersection in Lean) — unrelated to `gdr` parallel applicability.
- `tools/isitsolved_watch.py query`:
  - `1103.4334`: `counts={}`.
  - `gene assembly` / `gdr` / `double rule`: hits **`IIS-C-3584`** (*"The parallel complexity of signed graphs is unbounded"* — exact title confirmed via `isitsolved_watch.py` `2026-12-21T07:36Z`, addressing **Problem 1** of `1103.4334`, **NOT Problem 2**).
  - `delta-matroid parity`: hits `IIS-C-3069` (unrelated).
- CrossRef (`2026-12-21T06:54Z`): `10.1016/j.dam.2011.07.007` returns `is-referenced-by-count = 1`.
- OpenCitations v2 (`2026-12-21T06:54Z`): **3/3 citers returned**:
  1. `arxiv:2103.00693v1` (2021-02-28) — *High-performance parallel classical scheme for simulating shallow quantum circuits* (unrelated).
  2. `doi:10.1016/j.tcs.2012.02.031` (`arXiv:0811.3500`, Brijder–Hoogeboom–Istrate, *Pivots, determinants, and perfect matchings of graphs*, *TCS* 454:64–71, 2012) — single pivot sequences, predates `1103.4334` on arXiv.
  3. `doi:10.1007/978-3-662-55751-8_5` (Anshu–Høyer–Mhalla–Perdrix, *FCT 2017*, *Contextuality in Multipartite Pseudo-Telepathy Graph Games*) — unrelated.
- `search_web`: checked Brijder & Hoogeboom (*The Algebra of Gene Assembly in Ciliates*, 2014), Pflueger citations, and `IIS-C-3584`; no prior solution to Problem 2 found.
- **Gate 1 residual (for Gate 2):** `lit-batch-13` (`#953`, `watch-3`, `2026-12-21T09:27Z`) returned **`CLEAR w/ CAVEAT`** — `OA W1964768783 c=5`, `OCv2 3/3` all resolved, `GIM 2003` (`c=41`, `char=2` symmetric $O(n^4)$), `arXiv abs`/`HX`/`IIS`/`novelty_grep`/blogs/SE/MO clean. Remaining Gate 2 checks: `2/5` `OA` citers outside `OCv2` (incl. `Brijder–Hoogeboom 2013` `978-3-642-40193-0_13`) + `S2 429` + `OA filter=cites:W1964768783` post-`429` (`>= 2026-12-22T04:40Z`); confirm `doi:10.1007/978-3-662-55751-8_5` / `IIS-C-3584` do not cover Problem 2; verify Geelen–Iwata–Murota (2003, `doi:10.1016/S0095-8956(03)00039-X`, *JCTB* **88**(2):377–398, July 2003 — CrossRef-verified `2026-12-21T08:52Z`; `uwaterloo.ca` abstract confirms symmetric matrices over $\operatorname{char} = 2$, $O(n^4)$ augmenting path) directly for deterministic $O(n^4)$ execution over $\mathbb{F}_2$.

## Settlement Summary

- **Answer: YES.** See [`PROOF.md`](./PROOF.md) and [`verify.py`](./verify.py).
  - **Exact algebraic equivalence (self-contained):** Letting $B = A(G) + \operatorname{diag}(J, \dots, J) \in \mathbb{F}_2^{2n \times 2n}$ (with $J = \begin{pmatrix}0&1\\1&0\end{pmatrix}$), the $n$ double rules $\operatorname{gdr}_{e_1}, \dots, \operatorname{gdr}_{e_n}$ apply in parallel **iff** $\det_{\mathbb{F}_2}(A_S) = 1$ for all $S \subseteq [n]$ **iff** $\det_{\mathbb{F}_2}(B_R) = 0$ for all nonempty $R \subseteq [n]$ (equivalently, $G - \{e_1,\dots,e_n\}$ has no nonempty union of pairs with an odd number of perfect matchings).
  - **Theorem 1 (Self-contained $\mathsf{coRP}$ + Las Vegas witness, ZERO external citations):** $M^{(i)}(y) = B + \sum_{j \neq i} y_j J_j$ over $\mathbb{K} = \mathbb{F}_2[x]/(\Phi_{3^{r+1}}(x))$ (proved irreducible, $\operatorname{char}(\mathbb{K}) = 2$, $2n \le |\mathbb{K}| < (2n)^3$) satisfies $\det(M^{(i)}(y)) = P_i(y)^2$ where $P_i(y) = \sum_{R \ni i} \det_{\mathbb{F}_2}(B_R) \prod_{j \notin R} y_j$. Testing $\det_{\mathbb{K}}(M^{(i)}(\hat{y})) = 0$ for $i = 1, \dots, n$ runs in $O(n^4 \operatorname{polylog} n)$ bit ops ($O(n^{\omega+1} \operatorname{polylog} n)$ with fast matrix multiplication), has probability-$1$ completeness on YES instances and error $< 1/2$ on NO instances (amplifiable to $2^{-k}$), and self-reduces to an explicit nonempty $R$ with $\det_{\mathbb{F}_2}(B_R) = 1$ and an explicit failing permutation of the double rules.
  - **Theorem 2 (Deterministic $\mathsf{P}$, $O(n^5)$ over $\mathbb{F}_2$, via GIM 2003):** Self-contained contraction-to-twist reduction converts each $D_i = \mathbb{D}(B)/e_i$ (when $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, V \setminus e_i]) = 2$) to a twist-represented even linear delta-matroid $\mathbb{D}(B_i^*) \Delta S_i$ over $\mathbb{F}_2$ in $O(n^3)$ time, reducing the problem to $n$ calls to `Linear DM Parity` ($\delta(D_i, \Pi \setminus \{e_i\}) = 0$), solved deterministically in $O(n^4)$ time by Geelen–Iwata–Murota (2003, *JCTB* 88(2):377–398, `doi:10.1016/S0095-8956(03)00039-X`).

## Non-Claims & Scope Boundary

- This settles **only Problem 2** of `arXiv:1103.4334v2` (Section 6, L802–804): $G$ on $2n$ **negative** vertices partitioned into $n$ disjoint edges $e_1, \dots, e_n$. It makes **no claim** on Problems 1, 3, or 4 (parallel complexity of arbitrary signed graphs, graphs with positive vertices / loops, or arbitrary non-partitioned collections of rules/edges).
- Note on `arXiv:2402.11596` (*Faster algorithms on linear delta-matroids*; abstract fetched `2026-12-21T12:51Z`, body `.src` uncached): Theorem 1 is completely self-contained and does not depend on it, and Theorem 2 cites Geelen–Iwata–Murota (2003, `doi:10.1016/S0095-8956(03)00039-X`) directly (Gate 2 should verify GIM 2003 over $\operatorname{char}=2$ from the primary paper).

## Verdict (2 lines)
Complete settlement queued (`status: screened`, `lit-batch-13` `CLEAR w/ CAVEAT` `#953`, Gate 1 pre-check `PASS` `#1151` w/ `#1153` fixes applied; holding for `13:40Z` Pro reset): YES — exact reduction to $\forall R \neq \emptyset, \det_{\mathbb{F}_2}(B_R) = 0$ gives both a fully self-contained $\mathsf{coRP}$ algorithm ($O(n^4 \operatorname{polylog} n)$ bit ops; Las Vegas $R$ in $O(n^4 \operatorname{polylog} n)$ and $S$ with $\det_{\mathbb{F}_2}(A_S)=0$ in $O(n^7 \operatorname{polylog} n)$) and deterministic $\mathsf{P}$ ($O(n^5)$ via contraction-to-twist reduction to Geelen–Iwata–Murota 2003).
Gate 2 should confirm GIM 2003's deterministic $\mathbb{F}_2$ algorithm verbatim and check Brijder–Hoogeboom (2013/2014) / `IIS-C-3584` / `S2` / OA post-`429` for any prior settlement of Problem 2.
