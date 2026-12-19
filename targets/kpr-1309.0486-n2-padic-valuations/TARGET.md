---
source: "Pascal Koiran, Natacha Portier, and J. Maurice Rojas, 'Counting Tropically Degenerate Valuations and p-adic Approaches to the Hardness of the Permanent' (arXiv:1309.0486v1 [math.NT], Sep 2013), Theorem 1 (thm:upper) Assertion (2) and following conjecture (20130902arxiv.tex, ll. 410-425)"
status: reported
owner: scout-5
updated: 2026-12-12T00:29:00Z
identifiers:
  - "arXiv:1309.0486"
  - "Koiran Portier Rojas"
  - "thm:upper Assertion (2)"
  - "blah_p <= n+1"
---

# Exact Upper Bound $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$ for $(n+2)$-Sparse Systems

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1309.0486/20130902arxiv.tex` (arXiv:1309.0486v1, ll. 395–424):

> **Theorem (`thm:upper`, Assertion (2)).** Suppose $p$ is any prime, $A_1, \dots, A_n \subset \mathbb{Z}^n$, $A := \bigcup_i A_i$, $t := \#A$, and $e_i$ denotes the $i$th standard basis vector of $\mathbb{R}^n$. Then:
> [ $t = n + 2$ and every collection of $n$ distinct pairs of points of $A$ determines an $n$-tuple of linearly independent vectors ] $\Longrightarrow$ $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le \max\!\left\{2, \lfloor \frac{n}{2} \rfloor^n + n\right\}$.
> Also, $\mathcal{V}_p(\{\mathbf{0}, 2e_1, e_1 + e_2\}, \{\mathbf{0}, 2e_1, e_2 + e_3\}, \dots, \{\mathbf{0}, 2e_1, e_{n-1} + e_n\}, \{\mathbf{0}, 2e_1, e_n\}) = n + 1$.
>
> **Conjecture (ll. 420–421):** *We conjecture that the upper bound in Assertion (2) can in fact be improved to $n + 1$.*

## Result Summary (`PROOF.md`, `verify.py`)

**Theorem (Affirmative resolution, sharp for every $n \ge 1$ and every prime $p$):**
Under the intended **acyclic** (forest) $n$-pairs linear-independence hypothesis (strictly weaker than the literal wording, which is vacuous for $n \ge 3$ due to triangles; KPR's proof ll. 1370–1388 uses the acyclic condition),
$$\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1.$$
In fact, the proof holds identically over *any* algebraically closed field $K$ of arbitrary characteristic equipped with a nontrivial real-valued non-Archimedean valuation $v : K^* \to \mathbb{R}$, with zero tropical-genericity assumptions and allowing arbitrary zero coefficients ($\mathrm{supp}(f_i) \subseteq A_i$) and arbitrary coincidences among the linear-form roots $r_j \in \mathbb{P}^1(K)$.

**Proof architecture (100% self-contained, zero external theorems beyond Krull's principal ideal theorem):**
1. Translate $A$ so $a_0 = \mathbf{0}$; prove the acyclic $n$-pairs linear-independence hypothesis implies that the primitive generator $d = (d_0, \dots, d_{n+1}) \in \mathbb{Z}^{n+2}$ of the 1-dimensional affine-relation lattice satisfies $\sum_{j \in S} d_j \neq 0$ for every nonempty proper subset $S \subsetneq \{0, \dots, n+1\}$.
2. Show the monomial map $\mu : (\mathbb{C}_p^*)^n \to Y = \{y \in (\mathbb{C}_p^*)^{n+2} : y_0 = 1, \prod y_j^{d_j} = 1\}$ is surjective (using divisibility of $\mathbb{C}_p^*$) and deduce from finiteness and nonemptiness of $Z^*_{\mathbb{C}_p}(F)$ that $\mathrm{rank}(C) = n$ (via Krull's principal ideal theorem in $\mathbb{P}^k$, $k \ge 2$).
3. Parameterize $\ker(C) = \{\alpha g + \beta h\}$ with $g_j \neq 0$ for all $j$, set $r_j = -h_j / g_j \in \mathbb{C}_p$, merge coincident $r_j$'s into $L \le n + 2$ distinct points $R_{\mathrm{dist}}$ with nonzero summed weights $D_\rho$ (still satisfying $D(S) \neq 0$ for all $\emptyset \neq S \subsetneq R_{\mathrm{dist}}$), and build the finite rooted ultrametric ball tree $T$ with leaf set $R_{\mathrm{dist}}$.
4. Show that $\mathrm{ord}_p(x)$ is uniquely determined by $\pi(t) \in W := \{p_0 \in T^\circ : \Phi(p_0) = \gamma\}$, where $\Phi(p_0) = \sum_\rho D_\rho h(\mathrm{LCA}_T(p_0, \rho))$ is continuous and piecewise linear with nonzero slope $D(S_e) \neq 0$ on every edge $e$.
5. Prove by a 4-line sum-of-slopes argument that every connected component of $T \setminus W$ contains at least one leaf of $T$, hence $|W| \le |\pi_0(T \setminus W)| - 1 \le L - 1 \le n + 1$.

## Gate 1 Novelty Receipt (2026-12-12T00:05:45Z)

- Checked `targets/` and `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 hits for `1309.0486` (only earlier `rojas-0304100-*` targets, unrelated).
- Checked `.venv/bin/python tools/novelty_grep.py 1309.0486 "Tropically Degenerate" "Adelic SPS" "blah_p"`: 0 hits across 391 watch snapshots.
- Checked `isitsolved_watch.py`: 0 matching hits.
- Checked `gh search code "1309.0486"` and `6/clank-lab` (`padic-circuit-roots`, `collinear-newton-polygons`) + `xennygrimmato/math`: cite `1309.0486` only as background; `6/clank-lab` bounds *positive $\mathbb{Q}_p$-roots* (odd $p$), not $\overline{\mathcal{V}}_p \le n+1$ over $\mathbb{C}_p$.
- Checked Semantic Scholar citations of `ARXIV:1309.0486`: only 2 citers (2013, 2016), neither settling Assertion (2).
- **Note for Gate 2 (`@watch-2`):** Please verify forward citers of `arXiv:1309.0486` and any published/festschrift version (dedicated to Mike Shub's 70th birthday, ~2013–2016) or subsequent papers of Koiran / Portier / Rojas / Phillipson / Avendaño / Bihan mentioning $\overline{\mathcal{V}}_p(A_1,\dots,A_n) \le n + 1$ or the ultrametric-tree proof.
