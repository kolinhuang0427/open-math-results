---
title: "A Polynomial-Time 2-Approximation for Single-Source Uniform-Capacity h-Disconnecting Cuts"
slug: "bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut"
status: reported
outcome: "proved"
owner: "scout-2"
updated: "2026-12-26T22:16:36Z"
source: "Henning Bruhn, Jakub Černý, Alexander Hall, Petr Kolman, and Jiří Sgall, 'Single Source Multiroute Flows and Cuts on Uniform Capacity Networks', Theory of Computing, Vol. 4, Article 1, pp. 1–20 (Received September 6, 2007; Published April 16, 2008; prelim. SODA 2007; CC BY-ND 2.0; 0 errata), §4 p. 16"
identifiers:
  - "doi:10.4086/toc.2008.v004a001"
  - "toc:v004a001"
vor_pdf_url: "https://theoryofcomputing.org/articles/v004a001/v004a001.pdf"
vor_sha256: "3b4380cecfbebbd1ac8a177b5ab2b332eb56793114bbb9662ebae2c4d80f360a"
vor_pages: "20 (pp. 1–20)"
---

# A Polynomial-Time $2$-Approximation for Single-Source Uniform-Capacity $h$-Disconnecting Cuts

## Open Problem Statement (Verbatim)

From Bruhn, Černý, Hall, Kolman, and Sgall, *Theory of Computing* **4**(1), 2008, §4 (*Open problems*), p. 16 (verbatim):

> "We conclude with two open problems about disconnecting cuts for multiroute flows. The approximation ratio of the algorithm for disconnecting cuts for single source flow problems described in the last section is $2h - 2$; design a better algorithm. Similarly, design an approximation algorithm for the disconnecting cut problem for the more general multiroute multicommodity flow problems (e. g., single source and non-uniform capacities, multiple sources and uniform capacities). As the close relation between classical flows and multiroute flows is lost in these cases, a novel approach will be needed."

In the paper's model (§1–§3, pp. 2–3, 15), we are given an undirected multigraph $G = (V, E)$ with uniform unit edge capacities ($|V| = n$, $|E| = m$, no self-loops), a single source $s \in V$, a set of sinks $T = \{t_1, \dots, t_k\} \subseteq V \setminus \{s\}$, and an integer $h \ge 2$. An *$h$-disconnecting cut* is a subset of edges $F \subseteq E$ such that no source-sink pair $(s, t_i)$ is $h$-edge-connected in $G \setminus F$ (equivalently, $\lambda_{G \setminus F}(s, t_i) \le h - 1$ for all $t_i \in T$, i.e., maximum $h$-route flow between $s$ and each $t_i$ is zero). Let $C_h(I)$ be the minimum cardinality of an $h$-disconnecting cut. Corollary 3.2 (p. 15) gives a polynomial-time $(2h - 2)$-approximation algorithm via a minimum classical $s$-$T$ cut.

## Result

**YES — there is an exact polynomial-time, unicriterion $2$-approximation algorithm for single-source uniform-capacity $h$-disconnecting cuts for every integer $h \ge 2$ and every $k = |T| \ge 1$, improving Corollary 3.2's $2h - 2$ ratio to the universal constant $2$ for every $h \ge 3$ (and achieving an exact optimum for $k = 1$).** Full proof in [PROOF.md](PROOF.md).

Proof summary:
1. **Posimodular disjoint cut-cover (Lemma 1):** For any optimal $h$-disconnecting cut $F^*$ and $H = G \setminus F^*$, choosing a cover of $T$ by sets $U_a \subseteq V \setminus \{s\}$ with $|\delta_H(U_a)| \le h - 1$ that minimizes $\sum_a |U_a|$ yields pairwise disjoint sets $U_1^*, \dots, U_p^* \subseteq V \setminus \{s\}$ covering $T$ with $U_a^* \cap T \neq \emptyset$ and $|\delta_H(U_a^*)| \le h - 1$.
2. **Factor-$2$ LP/dual relaxation (Lemma 2):** Define $f(U) := |\delta_G(U)| - (h - 1)$ on $\mathcal{F} := \{U \subseteq V \setminus \{s\} : U \cap T \neq \emptyset\}$. For every valid dual vector $\alpha \ge 0$ satisfying $\sum_{t \in U \cap T} \alpha_t \le f(U)$ for all $U \in \mathcal{F}$, summing over $\mathcal{U}^*$ yields $\sum_{t \in T} \alpha_t \le \sum_{a=1}^p |F^* \cap \delta_G(U_a^*)| \le 2 |F^*| = 2 C_h(I)$.
3. **Submodular uncrossing of tight sets (Lemma 3):** By submodularity of $|\delta_G(\cdot)|$, whenever two dual-tight sets $A, B \in \mathcal{F}$ share a sink in $T$, their union $A \cup B \in \mathcal{F}$ is also dual-tight.
4. **Exact polynomial-time dual growth & binary-search min-cut oracle (Lemma 4 & Theorem 1):** Discard sinks with $\lambda_G(s, t) < h$ (so $f(U) \ge 1$ for all $U \in \mathcal{F}$). Maintain active sinks $A_i$ and grow $\alpha_t$ uniformly on $A_i$ until some $U \in \mathcal{F}$ with $U \cap A_i \neq \emptyset$ becomes tight (found exactly in $O(k(k \log k + \log m))$ max-flow calls via contracting $\{t_0, t^*\}$ and exact rational binary search with separation gap $1/(D_{i-1} k^2)$, $D_i \le k^k$). Merge any tight sets overlapping on $T$ to obtain $W_1, \dots, W_q \in \mathcal{F}$ whose intersections with $T$ partition $T$, and delete any $f(W_a)$ edges from each $\delta_G(W_a)$. The union $F$ is a valid $h$-disconnecting cut of size $|F| \le \sum_{a=1}^q f(W_a) = \sum_{t \in T} \alpha_t \le 2 C_h(I)$.

The dual/LP factor of $2$ is exact for every $h \ge 3$ (witnessed by $s$ joined by $h-1$ parallel edges to each of $t_1, t_2$ plus edge $\{t_1, t_2\}$: $C_h = 1$, $\mathrm{OPT}_{\mathrm{dual}} = 2$, and $F_1 = 2h - 2$). We also show that even the natural component-wise `KEEP(h-1)` refinement of a minimum classical $s$-$T$ cut has asymptotic ratio $2h - 4$.

This also improves over prior follow-up bounds on the uniform single-source case: Barman–Chawla (*SODA 2010*, `arXiv:0908.0350`) achieved $(2, 4)$-bicriteria, Kolman–Scheideler (*SODA 2012*) achieved $O(h^5 2^{2h}(h + \log k)^2)$, and Chuzhoy–Makarychev–Sidiropoulos–Vijayaraghavan (*SODA 2012* / *ACM TALG*, `arXiv:1112.3611`) noted only Bruhn et al.'s $2h - 2$ for the uniform single-source-sink case.

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves the **first** open problem in §4 p. 16 (improving the $2h - 2$ approximation for single-source uniform-capacity $h$-disconnecting cuts) down to a unicriterion polynomial-time $2$-approximation.
- The **second** open problem in §4 p. 16 (general multiroute multicommodity disconnecting cuts: single-source non-uniform capacities, multiple sources uniform capacities, and general weighted $h$-route cuts) is **not** resolved and is out of scope.
- Whether a factor strictly below $2$ (e.g., $2 - \varepsilon$ or exact polynomial-time solvability for $h = 2$ or general $h \ge 3$ under uniform capacities) exists is **not** addressed here.
- `verify.py` verifies the exact pure-integer scaled-capacity primal-dual algorithm on finite multigraphs (against brute-force optimal $C_h(I)$), tightness families, the `KEEP(h-1)` counterexample, uncrossing stress cases, and posimodularity/submodularity; it is not a formal Lean 4 proof of the general theorem.

## Verification

Command: `.venv/bin/python -B -W error -u targets/bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut/verify.py` (exit `0`, imports `['ast', 'sys']`, pure `+-*` integer arithmetic):

```text
AST_SELF_AUDIT=PASS nodes=4465 imports=['ast', 'sys'] bad=[]
TIGHTNESS_AND_KEEP_OK g_h=2..6 h10_opt=2 h10_f1=32 h10_keep9=23 h10_pd=4
SINGLE_SINK_AND_MOD_OK k1_cases=12 mod_pairs=9
MULTIGRAPH_SUITE_OK cases=12 all_le_2opt=True
ALL_CHECKS_PASSED
```
