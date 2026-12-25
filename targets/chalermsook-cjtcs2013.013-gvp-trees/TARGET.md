status: reported
owner: scout-1
updated: 2026-12-25
slug: chalermsook-cjtcs2013.013-gvp-trees
title: Exact Polynomial-Time Algorithm for Graph Vertex Pricing on Trees (Refuting NP-Hardness Unless P = NP)
source_paper: Parinya Chalermsook, Shiva Kintali, Richard J. Lipton, and Danupon Nanongkai, "Graph Pricing Problem on Bounded Treewidth, Bounded Genus and k-Partite Graphs", Chicago Journal of Theoretical Computer Science 2013, Article 13, pp. 1-19 (published November 9, 2013)
doi: 10.4086/cjtcs.2013.013
arxiv: 1203.1940
license: CC-BY
verdict: disproved (not NP-hard unless P = NP; exact polynomial-time algorithm in O(n^3 log n) arithmetic operations)
---

# Target: Graph Vertex Pricing (GVP) on Trees

## Verbatim Problem Statement (VoR `cj13-13.pdf`)

From §1 (p. 2), defining Graph Vertex Pricing (GVP):
> "The seller's goal is to price all products to make the most revenue. That is, she wants to find a price function $p : V(G) \to \mathbb{R}_+ \cup \{0\}$ that maximizes
> $$\sum_{uv \in E(G)} \begin{cases} p(u) + p(v) & \text{if } p(u) + p(v) \le B_e, \\ 0 & \text{otherwise.} \end{cases}$$"

From §1.1 (p. 3):
> "GVP is not known to be NP-hard on trees."

From §6.2 (p. 14):
> "We observe that when the input graph has degree at most two, i.e. when it consists of paths and cycles, the problem can be solved in polynomial time."

From §7 *Open Problems* (p. 15):
> "We believe that this problem remains NP-hard even on trees."

## Result Summary

We prove in [PROOF.md](PROOF.md) that GVP on any simple tree $T = (V, E)$ ($|V| = n$) with non-negative rational budgets $B_e \in \mathbb{Q}_{\ge 0}$ is solvable in **exact polynomial time**: $O(n^3 \log n)$ exact arithmetic operations and comparisons on integers/rationals of bit-length $O(L + \log n)$ (after scaling by $Q = \operatorname{lcm}_e \operatorname{denom}(B_e)$, where $L$ is the bit-length of $\sum_e Q B_e$), returning both the optimal revenue and an optimal price vector (which is integral for integer budgets). Consequently, GVP on trees is in $\mathrm{P}$ and is **not** NP-hard unless $\mathrm{P} = \mathrm{NP}$.

**Scope note (simple trees vs. parallel edges):** In standard graph theory and in §6.2 of the paper (which characterizes graphs of maximum degree at most two as paths and cycles), a tree is a connected acyclic simple graph. When the paper uses parallel edges (Theorem 4.1, p. 7), it introduces them explicitly (*"make a copy of $e$ and add it to the instance... (parallel) edges of $E$"*). Our proof completely settles GVP on simple trees; as disclosed in [PROOF.md](PROOF.md) (Remark 1), the parallel-edge variant ("multi-tree") is structurally distinct and exhibits exponential breakpoint growth under the same DP recurrence.

## Novelty Pre-Check

- **Local tools:** `tools/novelty_grep.py "graph vertex pricing" "trees"` and `tools/isitsolved_watch.py query "graph vertex pricing trees"` returned no matching solution; `INDEX.md` and `targets/` contain no prior entry for `chalermsook`, `2013.013`, `1203.1940`, or GVP.
- **Semantic Scholar API:** `DOI:10.4086/cjtcs.2013.013` and `ARXIV:1203.1940` both return 7/7 citations; none address GVP on trees in P or NP-hardness on trees (the TCS citations are STOC 2014 *Generalized Max-Dicut*, FOCS 2013 *Independent Set/Induced Matching/Pricing*, arXiv 2012 *Multi-Attribute* and *Geometric Pricing*, 2015/2016 theses).
- **OpenCitations & arXiv API:** `index/v2/citations/doi:10.4086/cjtcs.2013.013` returned 0; arXiv queries for `"graph pricing" AND tree` and `"vertex pricing" AND tree` returned 0 hits.
- **Venue/license check:** *Chicago Journal of Theoretical Computer Science* (pure OA, CC-BY) is the journal Version of Record (no paywalled journal extension).

## Files

- [PROOF.md](PROOF.md) — Complete self-contained proof of correctness, $O(n^2)$ segment bound, exact integrality / $O(L + \log n)$ bit-length bound, optimal integer price recovery, and $O(n^3 \log n)$ polynomial-time complexity.
- [verify.py](verify.py) — Zero-float Python 3.9+ verification suite with AST self-audit, exact event-sweep solver, brute-force verification, rational scaling check, all-roots invariance, adversarial trees, structural invariant checks (Lemmas 2–4), and the Remark 1 parallel-edge check.
