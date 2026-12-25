---
status: reported
outcome: proved
owner: audit-2
source: "Martin C. Cooper and Stanislav Živný, Tractable Triangles and Cross-Free Convexity in Discrete Optimisation, Journal of Artificial Intelligence Research 44 (2012), pp. 455–490"
vor_url: "https://www.jair.org/index.php/jair/article/view/10771"
license: "Diamond OA (JAIR, AI Access Foundation; VoR p. 455 notice: ©2012 AI Access Foundation. All rights reserved.)"
identifiers:
  doi: "10.1613/jair.3598"
  arxiv: "1401.5855"
updated: "2026-12-25T22:21:30Z"
---

# Polynomial-Time Solvability of Cross-Free Non-Convex VCSPs with Assignment-Sets of Size at Most 2 (Cooper and Živný, JAIR 2012)

## Target Paper Metadata

- **Title:** *Tractable Triangles and Cross-Free Convexity in Discrete Optimisation*
- **Authors:** Martin C. Cooper and Stanislav Živný
- **Venue:** *Journal of Artificial Intelligence Research* (JAIR), Vol. 44, 2012, pp. 455–490 (final journal full version of Cooper & Živný CP 2011 and IJCAI 2011; no subsequent journal extension)
- **DOI:** `10.1613/jair.3598`
- **VoR landing / PDF:** `https://www.jair.org/index.php/jair/article/view/10771` / `https://www.jair.org/index.php/jair/article/download/10771/25721` (36 pp., SHA-256 `04152fe9ce1e42127d961fefb6168a17b39790171b26bf25870da941745a660d`)
- **Author arXiv copy:** `arXiv:1401.5855`
- **Dates:** VoR p. 455 header: `Submitted 1/12; published 7/12`; JAIR OJS metadata `citation_date`: `2012/07/27`, `DC.Date.issued`: `2012-05-01`.
- **Access / Notice:** Pure diamond open access via AI Access Foundation on `jair.org`; VoR p. 455 footer notice reads `©2012 AI Access Foundation. All rights reserved.`

## Problem Statement (from Compiled VoR)

In Sections 2.1–2.2 (pp. 458–459) and Section 4.1 (p. 475), a general-valued VCSP instance $\mathcal{P}$ consists of $n$ variables $v_1, \dots, v_n$ with finite domains $D_1, \dots, D_n$ and cost structure $\overline{\mathbb{Q}}_+ = \mathbb{Q}_+ \cup \{\infty\}$ with standard addition $+$ ($a + \infty = \infty$). Let
$$A := \{\langle v_i, a \rangle : i \in \{1, \dots, n\},\; a \in D_i\}$$
denote the universe of all variable-value assignments, with $N := |A| = \sum_{i=1}^n |D_i|$. A solution $\mathbf{x} \in \prod_{i=1}^n D_i$ is identified with the set $\{\langle v_i, x_i \rangle : i = 1, \dots, n\} \subseteq A$.

- A family of **assignment-sets** $A_1, \dots, A_r \subseteq A$ is **cross-free** (p. 475) if for all $1 \le i, j \le r$, at least one of $A_i \subseteq A_j$, $A_i \supseteq A_j$, $A_i \cap A_j = \emptyset$, or $A_i \cup A_j = A$ holds.
- Given explicit assignment-sets $A_1, \dots, A_r \subseteq A$ and arbitrary (not necessarily convex) functions $g_i : \{0, \dots, s_i\} \to \overline{\mathbb{Q}}_+$ (where $s_i$ is the number of distinct variables occurring in $A_i$, Definition 4.1, p. 475), the objective is to minimize
  $$g(\mathbf{x}) = \sum_{i=1}^r g_i(|\mathbf{x} \cap A_i|)$$
  over all $\mathbf{x} \in \prod_{i=1}^n D_i$.

Cooper and Živný proved that cross-free **convex** VCSPs of arbitrary assignment-set size are solvable in polynomial time via network flows (Theorem 4.5, p. 476), that relaxing cross-freeness is NP-hard even for convex functions with $|A_i| \le 2$ over Boolean domains (Theorem 4.10, p. 481), and that relaxing convexity is NP-hard for laminar sets with $|A_i| \le 3$ over Boolean domains (Theorem 4.11, p. 481). For non-convex functions with $|A_i| \le 2$, they proved that domains of size $d > 3$ reduce in polynomial time to domains of size at most $3$ (Proposition 4.12, p. 482) and solved the Boolean case ($d = 2$) via Knuth-nestedness and treewidth $\le 3$ (Theorem 4.21, p. 485), while showing in Example 4.22 (p. 485) that domain size $3$ breaks Knuth-nestedness. They explicitly left open:

- **Section 4.4 (p. 482):** *"The tractability of cross-free non-convex VCSPs with assignment-sets of size 2 over domains of size 3 (or larger, by Proposition 4.12) is left as an open problem."*
- **Section 5 (Conclusions, p. 486):** *"We have left open one special case, namely the tractability of cross-free non-convex VCSPs with assignment-sets of size at most 2 and domains of size at most 3. (Assignment-sets of size 3 make the problem intractable even for Boolean domains, and assignment-sets of size 2 over Boolean domains have been shown tractable.)"*

## Verdict

**`YES` (`PROVED` — Polynomial-time solvable for all finite domains directly, closing the final open case of Cooper and Živný's cross-free convexity classification).**

Every general-valued cross-free (not necessarily convex) VCSP instance $\mathcal{P}$ given by explicit assignment-sets $A_1, \dots, A_r$ with $|A_i| \le 2$ and arbitrary cost functions $g_i : \{0, \dots, s_i\} \to \overline{\mathbb{Q}}_+$ (in fact, even arbitrary signed rational costs $g_i : \{0, \dots, s_i\} \to \mathbb{Q} \cup \{\infty\}$) over **arbitrary** finite domains $D_1, \dots, D_n$ can be solved to global optimality (or certified infeasible) in strongly polynomial time $O(r + N^2 \log N)$ arithmetic operations (and polynomial bit-time), where $N = \sum_{u=1}^n |D_u|$, by an exact linear-size reduction to **Minimum Weight Perfect Matching** in a simple undirected graph $\widetilde{H}$ with at most $5 N$ vertices and at most $\lfloor 11 N / 2 \rfloor$ edges.

Unlike Cooper and Živný's Theorem 4.5 (network flows) and Theorem 4.21 (Knuth-nestedness / bounded treewidth), our algorithm handles arbitrary non-planar, unbounded-treewidth, non-bipartite constraint topologies (such as arbitrary $3$-regular graphs over domain size $3$, where odd-set blossom inequalities are strictly necessary) directly over arbitrary finite domains without needing Proposition 4.12. Together with Theorems 4.5, 4.10, and 4.11 of Cooper and Živný (2012), this completes the full complexity dichotomy for cross-free and convex VCSPs parameterized by maximum assignment-set size and domain size.

## Scope and Non-Claims

- Following Cooper and Živný (§4.3, p. 481), the algorithm takes the explicit assignment-sets $A_1, \dots, A_r$ (with $|A_i| \le 2$) and tables $g_i : \{0, \dots, s_i\} \to \overline{\mathbb{Q}}_+$ as input; it also verifies cross-freeness of the explicit input in $O(r + N)$ time.
- **Non-claims:** We make no claim regarding the **implicit recognition problem** (deciding whether an arbitrary black-box/tabular VCSP has an equivalent cross-free decomposition), which Cooper and Živný already proved intractable in §4.3 (p. 481). We make no claim beyond $|A_i| \le 2$ for non-convex functions, as $|A_i| = 3$ is already NP-hard over Boolean domains (Theorem 4.11, p. 481). We do not claim a bipartite network-flow reduction: as demonstrated by our Petersen-graph example in `PROOF.md` and `verify.py` (Suite 4), the fractional matching LP without Edmonds' odd-set blossom inequalities has a strict integrality gap, so general non-bipartite weighted matching (Edmonds 1965; Gabow 1990) is genuinely required.

## Artifacts

- [PROOF.md](PROOF.md) — Complete self-contained proof (Lemmas 1–4, Theorem 1, Theorem 2 dichotomy, worked Example 4.22, and Petersen-graph blossom analysis).
- [verify.py](verify.py) — Pure-integer AST-audited exact verification script (`SUITE0`–`SUITE5`).
